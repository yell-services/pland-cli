// Extract the API routes the pland dashboard (https://cloud.pland.app/) calls.
//
// The bundles are untrusted data: they are downloaded into a fresh temp directory,
// parsed as text with acorn and never executed. acorn lives in its own temp
// directory, never next to the bundles:
//
//   TOOLS=$(mktemp -d) && npm i --prefix "$TOOLS" --ignore-scripts --no-audit --no-fund acorn@8 acorn-walk@8
//   node scripts/discover/extract.mjs "$TOOLS" [BUNDLE_DIR]
//
// Without BUNDLE_DIR it downloads index.html and every chunk it references,
// recursively. Writes scripts/discover/out/routes.json: a list of
// {method, path, query, body, service, fn, context}.
//
// How a route is found: every class method is walked as an entry point. Calls
// are followed into class methods (`this.m()`, `super.m()`, `this.someService.m()`
// resolved through the Angular injector factory, static `Cls.m()`) until they reach
// a request: backendService.getData/postData/... or httpClient.get/post/... on
// CURRENT_API_PATH. URL expressions are evaluated symbolically; unknown values
// become `{placeholder}`s. A base-class method such as `getAll()` only yields a
// route for the services it is actually called on.

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const [toolsDir, bundleArg] = process.argv.slice(2);
if (!toolsDir) {
  console.error("usage: node scripts/discover/extract.mjs TOOLS_DIR [BUNDLE_DIR]");
  process.exit(2);
}
const require = createRequire(path.join(path.resolve(toolsDir), "package.json"));
const acorn = require("acorn");
const walk = require("acorn-walk");

const BASE_URL = "https://cloud.pland.app/";
const OUT = path.join(path.dirname(fileURLToPath(import.meta.url)), "out", "routes.json");
const FILE_NAME = /^(?:main|chunk)-[A-Z0-9]+\.js$/;

// Request primitives of the dashboard's backend service, and their HTTP method.
const PRIM = Object.assign(Object.create(null), {
  getData: "GET", deleteData: "DELETE", postData: "POST", postFormData: "POST",
  patchData: "PATCH", putData: "PUT", getFile: "GET|POST", getPDF: "GET|POST",
});
const HTTP = Object.assign(Object.create(null), { get: "GET", post: "POST", patch: "PATCH", put: "PUT", delete: "DELETE" });
const API = "\u0003API";
const MAX_DEPTH = 7;
const MAX_ALT = 24;

// ---------------------------------------------------------------- download

async function download() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "pland-bundle-"));
  const get = async (name) => {
    const resp = await fetch(BASE_URL + name);
    if (!resp.ok) throw new Error(`GET ${name}: HTTP ${resp.status}`);
    return resp.text();
  };
  const index = await get("");
  const queue = [...index.matchAll(/(?:src|href)="((?:main|chunk)-[A-Z0-9]+\.js)"/g)].map((m) => m[1]);
  const seen = new Set();
  while (queue.length) {
    const name = queue.shift();
    if (seen.has(name) || !FILE_NAME.test(name)) continue;
    seen.add(name);
    const text = await get(name);
    fs.writeFileSync(path.join(dir, name), text);
    for (const m of text.matchAll(/["'/](chunk-[A-Z0-9]+\.js)["']/g)) queue.push(m[1]);
  }
  console.error(`downloaded ${seen.size} bundles into ${dir}`);
  return dir;
}

// ---------------------------------------------------------------- parse

const files = new Map(); // name -> {name, ast, locals, imports, exports}
const classes = new Map(); // class node -> ClassInfo

function parseFile(name, src) {
  const ast = acorn.parse(src, { ecmaVersion: "latest", sourceType: "module" });
  const file = { name, ast, src, locals: new Map(), imports: new Map(), exports: new Map() };
  walk.fullAncestor(ast, (node, _state, ancestors) => {
    node.parent = ancestors[ancestors.length - 2] ?? null;
    node.file = file;
  });
  for (const stmt of ast.body) {
    if (stmt.type === "ImportDeclaration") {
      for (const s of stmt.specifiers) {
        const imported = s.type === "ImportSpecifier" ? s.imported.name : "default";
        file.imports.set(s.local.name, { src: path.basename(stmt.source.value), imported });
      }
    } else if (stmt.type === "ExportNamedDeclaration") {
      for (const s of stmt.specifiers) file.exports.set(s.exported.name, s.local.name);
      if (stmt.declaration) declare(file.locals, stmt.declaration);
    } else {
      declare(file.locals, stmt);
    }
  }
  files.set(name, file);
}

function declare(map, stmt) {
  if (stmt.type === "VariableDeclaration") {
    for (const d of stmt.declarations) if (d.id.type === "Identifier") map.set(d.id.name, { init: d.init });
  } else if ((stmt.type === "ClassDeclaration" || stmt.type === "FunctionDeclaration") && stmt.id) {
    map.set(stmt.id.name, { decl: stmt });
  }
}

const isFn = (n) => n && /^(FunctionExpression|ArrowFunctionExpression|FunctionDeclaration)$/.test(n.type);
const isClass = (n) => n && (n.type === "ClassDeclaration" || n.type === "ClassExpression");
const propName = (m) => (m && !m.computed && m.property?.type === "Identifier" ? m.property.name : null);
const keyName = (k) => (k?.type === "Identifier" ? k.name : k?.type === "Literal" ? String(k.value) : null);

// Declarations and assignments of one function body, nested functions excluded.
const scopeCache = new WeakMap();
function scopeOf(fn) {
  let scope = scopeCache.get(fn);
  if (scope) return scope;
  scope = { decls: new Map(), assigns: new Map() };
  const visit = (node) => {
    if (!node || typeof node.type !== "string") return;
    if (node !== fn && isFn(node)) {
      if (node.type === "FunctionDeclaration" && node.id) scope.decls.set(node.id.name, { decl: node });
      return;
    }
    if (isClass(node)) {
      if (node.type === "ClassDeclaration" && node.id) scope.decls.set(node.id.name, { decl: node });
      return;
    }
    if (node.type === "VariableDeclarator" && node.id.type === "Identifier") {
      scope.decls.set(node.id.name, { init: node.init });
    }
    if (node.type === "AssignmentExpression" && node.left.type === "Identifier") {
      const list = scope.assigns.get(node.left.name) ?? [];
      list.push(node);
      scope.assigns.set(node.left.name, list);
    }
    for (const key of Object.keys(node)) {
      if (key === "parent" || key === "file") continue;
      const v = node[key];
      if (Array.isArray(v)) v.forEach(visit);
      else if (v && typeof v.type === "string") visit(v);
    }
  };
  visit(fn.type === "Program" ? fn : fn.body);
  scopeCache.set(fn, scope);
  return scope;
}

function paramIndex(fn, name) {
  for (let i = 0; i < fn.params.length; i++) {
    let p = fn.params[i];
    if (p.type === "AssignmentPattern") p = p.left;
    if (p.type === "RestElement") p = p.argument;
    if (p.type === "Identifier" && p.name === name) return i;
  }
  return -1;
}

// What `name` refers to at `node`: a parameter, a local, a class or a module binding.
function resolveName(name, node) {
  for (let cur = node.parent; cur; cur = cur.parent) {
    if (isFn(cur)) {
      const i = paramIndex(cur, name);
      if (i >= 0) return { kind: "param", fn: cur, index: i };
      const d = scopeOf(cur).decls.get(name);
      if (d) return { kind: "local", fn: cur, ...d };
    } else if (isClass(cur) && cur.id?.name === name) {
      return { kind: "class", cls: classes.get(cur) };
    } else if (cur.type === "Program") {
      return resolveModule(cur.file, name, 0);
    }
  }
  return null;
}

function resolveModule(file, name, hops) {
  const local = file.locals.get(name);
  if (local) return { kind: "local", fn: file.ast, ...local };
  const imp = file.imports.get(name);
  if (!imp || hops > 4) return null;
  const other = files.get(imp.src);
  const exported = other?.exports.get(imp.imported);
  return exported ? resolveModule(other, exported, hops + 1) : null;
}

function classOfBinding(b) {
  if (!b) return null;
  if (b.kind === "class") return b.cls;
  const node = b.decl ?? b.init;
  if (!node) return null;
  if (isClass(node)) return classes.get(node) ?? null;
  // var X = (() => { class n extends Y {...} return n })()
  if (node.type === "CallExpression" && isFn(node.callee) && node.arguments.length === 0) {
    const body = node.callee.body.body ?? [];
    const ret = body.find((s) => s.type === "ReturnStatement");
    const arg = ret?.argument?.type === "SequenceExpression"
      ? ret.argument.expressions.at(-1) : ret?.argument;
    if (arg?.type === "Identifier") {
      const decl = scopeOf(node.callee).decls.get(arg.name);
      const target = decl?.decl ?? decl?.init;
      if (isClass(target)) return classes.get(target) ?? null;
    }
  }
  return null;
}

const classOfIdent = (id) => (id?.type === "Identifier" ? classOfBinding(resolveName(id.name, id)) : null);

// ---------------------------------------------------------------- classes

function collectClasses() {
  for (const file of files.values()) {
    walk.full(file.ast, (node) => {
      if (isClass(node)) {
        classes.set(node, {
          node, file, id: node.id?.name ?? null, methods: new Map(), statics: new Map(),
          ctor: null, fields: new Map(), staticFields: new Map(), fac: null, selector: null,
          isService: false, binding: null,
        });
      }
    });
  }
  for (const info of classes.values()) {
    for (const el of info.node.body.body) {
      if (el.type === "MethodDefinition") {
        const name = keyName(el.key);
        if (el.kind === "constructor") info.ctor = el.value;
        else if (name) (el.static ? info.statics : info.methods).set(name, el.value);
      } else if (el.type === "PropertyDefinition" && el.value) {
        const name = keyName(el.key);
        if (!name) continue;
        if (isFn(el.value)) (el.static ? info.statics : info.methods).set(name, el.value);
        else (el.static ? info.staticFields : info.fields).set(name, el.value);
      } else if (el.type === "StaticBlock") {
        for (const stmt of el.body) staticAssign(info, stmt.expression);
      }
    }
    if (info.ctor) {
      walk.simple(info.ctor.body, {
        AssignmentExpression(a) {
          if (a.left.type === "MemberExpression" && a.left.object.type === "ThisExpression" && propName(a.left)) {
            if (!info.fields.has(propName(a.left))) info.fields.set(propName(a.left), a.right);
          }
        },
      });
    }
    const p = info.node.parent;
    if (p?.type === "VariableDeclarator") info.binding = p.id.name;
  }
  // `t.ɵfac = ...` written after the class inside its IIFE.
  for (const file of files.values()) {
    walk.simple(file.ast, {
      AssignmentExpression(a) {
        const name = propName(a.left);
        if ((name === "ɵfac" || name === "ɵprov" || name === "ɵcmp") && a.left.object.type === "Identifier") {
          const info = classOfIdent(a.left.object);
          if (info) staticAssign(info, a);
        }
      },
    });
  }
  // Name the class after the variable that holds its IIFE.
  for (const file of files.values()) {
    for (const [name, b] of file.locals) {
      const info = classOfBinding({ kind: "local", ...b });
      if (info && !info.binding) info.binding = name;
    }
  }
}

function staticAssign(info, expr) {
  if (!expr) return;
  if (expr.type === "SequenceExpression") return expr.expressions.forEach((e) => staticAssign(info, e));
  if (expr.type !== "AssignmentExpression" || expr.left.type !== "MemberExpression") return;
  const name = propName(expr.left);
  if (!name) return;
  if (name === "ɵfac") info.fac = expr.right;
  else if (name === "ɵprov") info.isService = true;
  else if (name === "ɵcmp") {
    const cfg = expr.right.arguments?.[0];
    const sel = cfg?.properties?.find((p) => keyName(p.key) === "selectors");
    const first = sel?.value?.elements?.[0]?.elements?.[0];
    if (first?.type === "Literal") info.selector = String(first.value);
  } else info.staticFields.set(name, expr.right);
}

const superOf = (info) => (info?.node.superClass ? classOfIdent(info.node.superClass) : null);

function* chain(info) {
  for (let c = info, n = 0; c && n < 20; c = superOf(c), n++) yield c;
}

function findMethod(info, name, isStatic) {
  for (const c of chain(info)) {
    const fn = (isStatic ? c.statics : c.methods).get(name);
    if (fn) return { fn, owner: c };
  }
  return null;
}

// Angular injector: constructor parameter k is the k-th token of the ɵfac `new(t||n)(he(A), he(B))`.
const injectCache = new Map();
function injected(info) {
  if (injectCache.has(info)) return injectCache.get(info);
  const map = new Map();
  injectCache.set(info, map);
  for (const c of chain(info)) {
    if (!c.ctor) continue;
    let tokens = [];
    if (c.fac) {
      walk.simple(c.fac, {
        NewExpression(n) {
          if (n.arguments.length > tokens.length) tokens = n.arguments;
        },
      });
    }
    walk.simple(c.ctor.body, {
      AssignmentExpression(a) {
        const prop = a.left.type === "MemberExpression" && a.left.object.type === "ThisExpression" && propName(a.left);
        if (!prop || map.has(prop)) return;
        let token = null;
        if (a.right.type === "Identifier") {
          const i = paramIndex(c.ctor, a.right.name);
          if (i >= 0 && tokens[i]?.type === "CallExpression") token = tokens[i].arguments[0];
        } else if (a.right.type === "CallExpression" && a.right.callee.type === "Identifier"
                   && a.right.arguments[0]?.type === "Identifier") {
          token = a.right.arguments[0]; // inject(Token)
        }
        const target = classOfIdent(token);
        if (target) map.set(prop, target);
      },
    });
  }
  for (const c of chain(info)) {
    for (const [prop, value] of c.fields) {
      if (map.has(prop) || value.type !== "CallExpression" || value.callee.type !== "Identifier") continue;
      const target = classOfIdent(value.arguments[0]);
      if (target) map.set(prop, target);
    }
  }
  return map;
}

// ---------------------------------------------------------------- symbolic strings

const ph = (hint) => `\u0001${hint ?? ""}\u0002`;
const FREE = "\u0004";

function product(lists) {
  let out = [{ s: "", q: new Set() }];
  for (const alts of lists) {
    const next = [];
    for (const a of out) for (const b of alts) next.push({ s: a.s + b.s, q: new Set([...a.q, ...b.q]) });
    out = next.slice(0, MAX_ALT);
  }
  return out;
}

function hint(node, ctx, depth = 0) {
  if (!node || depth > 6) return null;
  switch (node.type) {
    case "MemberExpression": return propName(node);
    case "Identifier": {
      const b = bindingOf(node, ctx);
      if (b?.arg) return hint(b.arg.node, b.arg.ctx, depth + 1);
      if (b?.init) return hint(b.init, ctx, depth + 1);
      // A parameter of an entry method or a callback: callers fill it in, possibly with a literal.
      if (b?.kind === "param" && (b.nested || (!b.def && ctx.args == null))) return FREE;
      return null;
    }
    case "CallExpression": {
      const name = propName(node.callee);
      if (node.callee.type === "Identifier" || name === "toString" || name === "trim") {
        return hint(node.arguments[0] ?? node.callee.object, ctx, depth + 1);
      }
      if (name && /^get[A-Z]/.test(name)) return name[3].toLowerCase() + name.slice(4);
      return null;
    }
    case "LogicalExpression": return hint(node.left, ctx, depth + 1) ?? hint(node.right, ctx, depth + 1);
    case "ConditionalExpression":
      return hint(node.consequent, ctx, depth + 1) ?? hint(node.alternate, ctx, depth + 1);
    default: return null;
  }
}

// Binding of an identifier in ctx: the caller's argument for a parameter, or a declaration.
function bindingOf(id, ctx) {
  const b = resolveName(id.name, id);
  if (!b) return null;
  if (b.kind === "param") {
    if (b.fn !== ctx.fn) return { kind: "param", nested: true };
    const param = b.fn.params[b.index];
    const arg = ctx.args?.[b.index];
    const given = arg && !(arg.node.type === "Literal" && arg.node.value === null)
      && !(arg.node.type === "Identifier" && arg.node.name === "undefined");
    return {
      kind: "param", fn: b.fn, name: id.name,
      arg: given ? arg : null,
      def: param.type === "AssignmentPattern" ? param.right : null,
    };
  }
  return b;
}

function evalStr(node, ctx, depth = 0) {
  if (!node || depth > 40) return null;
  switch (node.type) {
    case "Literal":
      return typeof node.value === "string" || typeof node.value === "number"
        ? [{ s: String(node.value), q: new Set() }] : null;
    case "TemplateLiteral": {
      const parts = [];
      node.quasis.forEach((quasi, i) => {
        parts.push([{ s: quasi.value.cooked ?? "", q: new Set() }]);
        const expr = node.expressions[i];
        if (expr) parts.push(evalStr(expr, ctx, depth + 1) ?? [{ s: ph(hint(expr, ctx)), q: new Set() }]);
      });
      return product(parts);
    }
    case "BinaryExpression": {
      if (node.operator !== "+") return null;
      const l = evalStr(node.left, ctx, depth + 1);
      const r = evalStr(node.right, ctx, depth + 1);
      if (!l && !r) return null;
      return product([
        l ?? [{ s: ph(hint(node.left, ctx)), q: new Set() }],
        r ?? [{ s: ph(hint(node.right, ctx)), q: new Set() }],
      ]);
    }
    case "ConditionalExpression":
      return alts(evalStr(node.consequent, ctx, depth + 1), evalStr(node.alternate, ctx, depth + 1));
    case "LogicalExpression":
      if (node.operator === "&&") return evalStr(node.right, ctx, depth + 1);
      return alts(evalStr(node.left, ctx, depth + 1), evalStr(node.right, ctx, depth + 1));
    case "SequenceExpression": return evalStr(node.expressions.at(-1), ctx, depth + 1);
    case "AssignmentExpression": return node.operator === "=" ? evalStr(node.right, ctx, depth + 1) : null;
    case "Identifier": return evalIdent(node, ctx, depth);
    case "MemberExpression": return evalMember(node, ctx, depth);
    case "CallExpression": return evalCall(node, ctx, depth);
    default: return null;
  }
}

function alts(...lists) {
  const out = lists.filter(Boolean).flat().slice(0, MAX_ALT);
  return out.length ? out : null;
}

function evalIdent(node, ctx, depth) {
  const b = bindingOf(node, ctx);
  if (!b || b.nested || b.kind === "class") return null;
  const key = `${b.fn?.file?.name}:${b.fn?.start}:${node.name}`;
  if (ctx.guard.has(key)) return [{ s: "", q: new Set() }]; // self-reference inside its own update
  ctx.guard.add(key);
  try {
    let base;
    if (b.kind === "param" && b.arg) base = evalStr(b.arg.node, b.arg.ctx, depth + 1);
    else if (b.kind === "param") base = b.def ? evalStr(b.def, ctx, depth + 1) : null;
    else base = b.init ? evalStr(b.init, ctx, depth + 1) : null;
    // Later assignments: plain ones are alternatives, `v += ...`/`v = f(v, ...)` only add query names.
    const assigns = b.fn ? scopeOf(b.fn).assigns.get(node.name) ?? [] : [];
    const extra = [];
    const query = new Set();
    for (const a of assigns) {
      if (!(b.kind === "param" && b.arg) && a.operator === "=" && !mentions(a.right, node.name)) {
        extra.push(evalStr(a.right, ctx, depth + 1));
      } else if (a.operator === "+=" || mentions(a.right, node.name)) {
        for (const v of evalStr(a.right, ctx, depth + 1) ?? []) {
          v.q.forEach((x) => query.add(x));
          queryNames(v.s).forEach((x) => query.add(x));
        }
      }
    }
    const out = alts(base, ...extra);
    if (out && query.size) out.forEach((v) => query.forEach((x) => v.q.add(x)));
    return out;
  } finally {
    ctx.guard.delete(key);
  }
}

function mentions(node, name) {
  let found = false;
  walk.full(node, (n) => { if (n.type === "Identifier" && n.name === name) found = true; });
  return found;
}

function evalMember(node, ctx, depth) {
  const name = propName(node);
  if (name === "CURRENT_API_PATH") return [{ s: API, q: new Set() }];
  if (!name) return null;
  if (node.object.type === "ThisExpression" && ctx.thisClass) {
    for (const c of chain(ctx.thisClass)) {
      const field = (ctx.isStatic ? c.staticFields : c.fields).get(name);
      if (!field) continue;
      const v = evalStr(field, { ...ctx, fn: c.ctor ?? ctx.fn, args: null, thisClass: c }, depth + 1);
      return v && v.every((x) => !x.s.includes("\u0001")) ? v : null;
    }
    return null;
  }
  const cls = node.object.type === "Identifier" ? classOfIdent(node.object) : null;
  if (cls) {
    for (const c of chain(cls)) {
      const field = c.staticFields.get(name);
      if (field) return evalStr(field, { ...ctx, thisClass: c, isStatic: true, args: null }, depth + 1);
    }
  }
  return null;
}

function evalCall(node, ctx, depth) {
  const name = propName(node.callee);
  if (name === "getApiPath") return [{ s: API, q: new Set() }];
  const target = callTarget(node, ctx);
  if (target) {
    if (depth > 30) return null;
    const sub = calleeCtx(target, node, ctx);
    const out = [];
    walk.simple(target.fn.body, {
      ReturnStatement(r) {
        if (enclosingFn(r) === target.fn) out.push(evalStr(r.argument, sub, depth + 1));
      },
    });
    if (target.fn.body.type !== "BlockStatement") out.push(evalStr(target.fn.body, sub, depth + 1));
    return alts(...out);
  }
  // URL helpers such as Filter.addSearchFiltersToUrl(url, filters) pass the URL through.
  if (name && node.callee.object.type !== "ThisExpression" && /url|query|param|filter|option/i.test(name)) {
    const base = evalStr(node.arguments[0], ctx, depth + 1);
    if (!base || !base.every((v) => v.s === "" || v.s.startsWith("/") || v.s.startsWith(API))) return null;
    const names = new Set();
    node.arguments.slice(1).forEach((a) => collectNames(a, ctx, names));
    base.forEach((v) => names.forEach((x) => v.q.add(x)));
    return base;
  }
  return null;
}

function enclosingFn(node) {
  for (let cur = node.parent; cur; cur = cur.parent) if (isFn(cur)) return cur;
  return null;
}

function queryNames(s) {
  const i = s.indexOf("?");
  if (i < 0) return [];
  return s.slice(i + 1).split("&").map((kv) => kv.split("=")[0]).filter((k) => /^[A-Za-z_][\w.[\]-]*$/.test(k));
}

// Object keys, `new Filter("name", v)` elements and `.set("name", v)` chains, through bindings.
function collectNames(node, ctx, out, depth = 0) {
  if (!node || depth > 8) return out;
  switch (node.type) {
    case "ObjectExpression":
      for (const p of node.properties) {
        if (p.type === "SpreadElement") collectNames(p.argument, ctx, out, depth + 1);
        else if (keyName(p.key)) out.add(keyName(p.key));
      }
      break;
    case "ArrayExpression":
      for (const el of node.elements) {
        if (el && (el.type === "NewExpression" || el.type === "CallExpression")
            && el.arguments[0]?.type === "Literal" && typeof el.arguments[0].value === "string") {
          out.add(el.arguments[0].value);
        } else collectNames(el, ctx, out, depth + 1);
      }
      break;
    case "Identifier": {
      const b = bindingOf(node, ctx);
      if (b?.kind === "param" && b.arg) collectNames(b.arg.node, b.arg.ctx, out, depth + 1);
      else if (b?.kind === "param" && b.def) collectNames(b.def, ctx, out, depth + 1);
      else if (b?.init) {
        collectNames(b.init, ctx, out, depth + 1);
        const fn = b.fn;
        // later `x.key = ...` / `x = x.set("key", ...)` on the same variable
        if (fn) {
          walk.simple(fn.type === "Program" ? fn : fn.body, {
            AssignmentExpression(a) {
              if (a.left.type === "MemberExpression" && a.left.object.type === "Identifier"
                  && a.left.object.name === node.name && propName(a.left)) out.add(propName(a.left));
              if (a.left.type === "Identifier" && a.left.name === node.name && a.right !== b.init) {
                collectNames(a.right, ctx, out, depth + 1);
              }
            },
          });
        }
      }
      break;
    }
    case "CallExpression": {
      const name = propName(node.callee);
      if ((name === "set" || name === "append") && node.arguments[0]?.type === "Literal") {
        out.add(String(node.arguments[0].value));
        collectNames(node.callee.object, ctx, out, depth + 1);
      } else if (name === "stringify" || node.callee.type === "Identifier") {
        collectNames(node.arguments[0], ctx, out, depth + 1);
      } else if (name === "assign") {
        node.arguments.forEach((a) => collectNames(a, ctx, out, depth + 1));
      }
      break;
    }
    case "MemberExpression": {
      const cls = node.object.type === "Identifier" ? classOfIdent(node.object) : null;
      const field = cls && [...chain(cls)].map((c) => c.staticFields.get(propName(node))).find(Boolean);
      if (field) collectNames(field, ctx, out, depth + 1);
      break;
    }
    case "ConditionalExpression":
      collectNames(node.consequent, ctx, out, depth + 1);
      collectNames(node.alternate, ctx, out, depth + 1);
      break;
    case "LogicalExpression":
      collectNames(node.left, ctx, out, depth + 1);
      collectNames(node.right, ctx, out, depth + 1);
      break;
    default:
  }
  return out;
}

// ---------------------------------------------------------------- calls

// The class method a call lands in, with the class `this` will be.
function callTarget(call, ctx) {
  const callee = call.callee;
  if (callee.type === "Identifier") {
    const fn = functionOf(callee);
    return fn && { fn, owner: null, name: callee.name, thisClass: null, isStatic: false };
  }
  const name = propName(callee);
  if (!name) return null;
  const obj = callee.object;
  if (obj.type === "ThisExpression" && ctx.thisClass) {
    const m = findMethod(ctx.thisClass, name, ctx.isStatic);
    return m && { ...m, name, thisClass: ctx.thisClass, isStatic: ctx.isStatic };
  }
  if (obj.type === "Super" && ctx.owner) {
    const parent = superOf(ctx.owner);
    const m = parent && findMethod(parent, name, ctx.isStatic);
    return m && { ...m, name, thisClass: ctx.thisClass, isStatic: ctx.isStatic };
  }
  if (obj.type === "Identifier") {
    const cls = classOfIdent(obj);
    const m = cls && findMethod(cls, name, true);
    if (m) return { ...m, name, thisClass: cls, isStatic: true };
  }
  const svc = instanceClass(obj, ctx, 0);
  const m = svc && findMethod(svc, name, false);
  return m && { ...m, name, thisClass: svc, isStatic: false };
}

// The class of the instance an expression holds: an injected service, also when it
// is handed down as an argument (`open(this.paymentService)` -> `open(e){e.updateEntity(...)}`).
function instanceClass(node, ctx, depth) {
  if (!node || depth > 6) return null;
  if (node.type === "ThisExpression") return ctx.isStatic ? null : ctx.thisClass;
  if (node.type === "MemberExpression" && propName(node)) {
    const holder = instanceClass(node.object, ctx, depth + 1);
    return holder ? injected(holder).get(propName(node)) ?? null : null;
  }
  if (node.type === "Identifier") {
    const b = bindingOf(node, ctx);
    if (b?.kind === "param" && b.arg) return instanceClass(b.arg.node, b.arg.ctx, depth + 1);
    if (b?.kind === "local" && b.init) return instanceClass(b.init, ctx, depth + 1);
  }
  return null;
}

function calleeCtx(target, call, ctx) {
  return {
    fn: target.fn, thisClass: target.thisClass, owner: target.owner, isStatic: target.isStatic,
    name: target.name, args: call.arguments.map((a) => ({ node: a, ctx })), guard: ctx.guard,
  };
}

function mentionsApi(node) {
  let found = false;
  walk.full(node, (n) => {
    if (propName(n) === "CURRENT_API_PATH" || propName(n) === "getApiPath") found = true;
  });
  return found;
}

// A call that sends a request: {call, method, url, body, opts}.
function requestOf(call, ctx) {
  const name = propName(call.callee);
  if (!name) return null;
  const recv = call.callee.object;
  const recvName = recv.type === "Identifier" ? recv.name : propName(recv) ?? "";
  if (PRIM[name]) {
    const backend = /backend/i.test(recvName);
    if (!backend && callTarget(call, ctx)) return null;
    let method = PRIM[name];
    if (method === "GET|POST") {
      const a1 = call.arguments[1];
      method = a1 && !(a1.type === "Literal" && a1.value === null) ? "POST" : "GET";
    }
    const hasBody = ["POST", "PATCH", "PUT"].includes(method);
    return { call, method, url: call.arguments[0], body: hasBody ? call.arguments[1] : null, opts: null };
  }
  if (HTTP[name] && call.arguments[0] && (/^http/i.test(recvName) || mentionsApi(call.arguments[0]))) {
    const hasBody = ["post", "patch", "put"].includes(name);
    return {
      call, method: HTTP[name], url: call.arguments[0],
      body: hasBody ? call.arguments[1] : null, opts: call.arguments[hasBody ? 2 : 1] ?? null,
    };
  }
  return null;
}

const callsCache = new WeakMap();
function callsOf(fn) {
  let calls = callsCache.get(fn);
  if (!calls) {
    calls = [];
    walk.full(fn.body, (n) => { if (n.type === "CallExpression") calls.push(n); });
    callsCache.set(fn, calls);
  }
  return calls;
}

// Functions that can reach a request, by fixpoint (over-approximation): a method counts
// by name (any class), a plain function by node.
const reaching = new Set(Object.keys(PRIM));
const reachFns = new WeakSet();
function computeReaching() {
  const entries = [];
  const seen = new WeakSet();
  const add = (fn, name) => {
    if (seen.has(fn)) return;
    seen.add(fn);
    const entry = { fn, name, names: new Set(), targets: [], http: false };
    for (const c of callsOf(fn)) {
      const n = propName(c.callee);
      if (n) entry.names.add(n);
      if (HTTP[n] && c.arguments[0] && mentionsApi(c.arguments[0])) entry.http = true;
      const target = c.callee.type === "Identifier" ? functionOf(c.callee) : null;
      if (target) entry.targets.push(target);
    }
    entries.push(entry);
    entry.targets.forEach((t) => add(t, null));
  };
  for (const info of classes.values()) {
    for (const [name, fn] of [...info.methods, ...info.statics]) add(fn, name);
    if (info.ctor) add(info.ctor, null);
  }
  for (let changed = true; changed;) {
    changed = false;
    for (const e of entries) {
      if (reachFns.has(e.fn)) continue;
      if (e.http || [...e.names].some((n) => reaching.has(n)) || e.targets.some((t) => reachFns.has(t))) {
        reachFns.add(e.fn);
        if (e.name) reaching.add(e.name);
        changed = true;
      }
    }
  }
}

function functionOf(id) {
  const b = resolveName(id.name, id);
  const node = b?.decl ?? b?.init;
  return node && isFn(node) ? node : null;
}

const dynamicNames = new Set(); // methods called on a receiver whose class is only known at runtime

function analyze(fn, ctx, depth, stack, hits) {
  const frame = { cls: ctx.thisClass, owner: ctx.owner, name: ctx.name, fn };
  for (const call of callsOf(fn)) {
    const req = requestOf(call, ctx);
    if (req) {
      emit(req, ctx, [frame], hits);
      continue;
    }
    const target = callTarget(call, ctx);
    const callee = call.callee;
    if (!target && propName(callee) && callee.object.type !== "ThisExpression" && callee.object.type !== "Super") {
      dynamicNames.add(propName(callee));
    }
    if (!target || depth >= MAX_DEPTH || !(reachFns.has(target.fn) || (target.owner && reaching.has(target.name)))) continue;
    const key = target.fn;
    if (stack.includes(key)) continue;
    const sub = [];
    analyze(target.fn, calleeCtx(target, call, ctx), depth + 1, [...stack, key], sub);
    if (sub.length) resolved.add(call);
    for (const h of sub) hits.push({ ...h, frames: [frame, ...h.frames] });
  }
}

const resolved = new WeakSet(); // request calls that yielded a route

// How many callers up the URL is a parameter handed down unchanged (or through a URL helper).
function passThroughDepth(node, ctx) {
  let n = 0;
  for (let i = 0; i < 20 && node; i++) {
    const name = node.type === "CallExpression" ? propName(node.callee) : null;
    if (name && node.callee.object.type !== "ThisExpression" && /url|query|param|filter|option/i.test(name)) {
      node = node.arguments[0];
      continue;
    }
    if (node.type !== "Identifier") break;
    const b = bindingOf(node, ctx);
    if (b?.kind !== "param" || !b.arg) break;
    ({ node, ctx } = b.arg);
    n++;
  }
  return n;
}

function emit(req, ctx, frames, hits) {
  const urls = evalStr(req.url, ctx) ?? [];
  const body = req.body ? [...collectNames(req.body, ctx, new Set())] : [];
  const optQuery = new Set();
  if (req.opts?.type === "ObjectExpression") {
    const params = req.opts.properties.find((p) => keyName(p.key) === "params");
    if (params) collectNames(params.value, ctx, optQuery);
  }
  for (const u of urls) {
    const s = u.s.startsWith(API) ? u.s.slice(API.length) : u.s;
    if (s.includes(API)) continue;
    const [rawPath] = s.split(/[?#]/);
    if (!rawPath.startsWith("/")) continue;
    const query = new Set([...u.q, ...queryNames(s), ...optQuery]);
    hits.push({ method: req.method, rawPath, query, body, frames, passThrough: passThroughDepth(req.url, ctx) });
    resolved.add(req.call);
  }
}

// ---------------------------------------------------------------- naming

const STOP = /^(?:true|false|null|GET|POST|PATCH|PUT|DELETE|json|blob|text|arraybuffer|application\/json)$/;
function labelStrings(fn) {
  const out = [];
  walk.full(fn.body, (n) => {
    if (n.type === "Literal" && typeof n.value === "string") {
      const v = n.value.trim();
      if (v.length >= 3 && v.length <= 80 && /^[A-Za-zÄÖÜäöüß]/.test(v) && !STOP.test(v)
          && /[ ._]/.test(v) && !/[{}<>;=\\]|https?:|\.(?:js|css|png|svg)$|^\d/.test(v)) out.push(v);
    }
  });
  return out;
}

const SINGULAR = (s) => s.replace(/ies$/, "y").replace(/(?<=s)es$/, "").replace(/s$/, "");

// Placeholder markers -> `{name}`; `free` flags placeholders filled in by callers
// (an entry method's or a callback's parameter).
function cleanPath(raw) {
  const segs = raw.replace(/\/{2,}/g, "/").split("/");
  const used = new Set();
  const free = [];
  let prev = null;
  const out = segs.map((seg, i) => {
    if (i === 0) return seg;
    if (!seg.includes("\u0001")) {
      prev = seg;
      return seg;
    }
    if (!/^\u0001[^\u0002]*\u0002$/.test(seg)) {
      prev = null;
      return seg.replace(/\u0001([^\u0002]*)\u0002/g, (_m, h) => {
        free.push(h === FREE);
        return "{value}";
      });
    }
    free.push(seg.slice(1, -1) === FREE);
    let name = seg.slice(1, -1).replace(/[^A-Za-z0-9_]/g, "");
    if (!name || /^_?id$/i.test(name)) name = "id";
    if (i === 1) name = "entity";
    if (used.has(name) && prev) name = SINGULAR(prev).replace(/[^A-Za-z0-9]/g, "") + "Id";
    for (let k = 2; used.has(name); k++) name = name.replace(/\d*$/, String(k));
    used.add(name);
    prev = null;
    return `{${name}}`;
  });
  return { path: out.join("/"), free };
}

// ---------------------------------------------------------------- main

function serviceNames() {
  const counts = new Map();
  for (const info of classes.values()) {
    for (const [prop, target] of injected(info)) {
      const c = counts.get(target) ?? new Map();
      c.set(prop, (c.get(prop) ?? 0) + 1);
      counts.set(target, c);
    }
  }
  const names = new Map();
  for (const info of classes.values()) {
    const c = counts.get(info);
    const best = c && [...c].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))[0][0];
    names.set(info, best ?? info.selector ?? `${info.file.name.replace(/\.js$/, "")}:${info.binding ?? info.id ?? "?"}`);
  }
  return names;
}

function extract() {
  collectClasses();
  computeReaching();
  const names = serviceNames();
  const routes = new Map();
  const run = (fn, thisClass, owner, isStatic, name) => {
    const hits = [];
    analyze(fn, { fn, thisClass, owner, isStatic, name, args: null, guard: new Set() }, 0, [fn], hits);
    for (const h of hits) record(routes, h, names);
  };
  for (const info of classes.values()) {
    for (const [isStatic, table] of [[false, info.methods], [true, info.statics]]) {
      for (const [name, fn] of table) if (reachFns.has(fn)) run(fn, info, info, isStatic, name);
    }
    if (info.ctor && reachFns.has(info.ctor)) run(info.ctor, info, info, false, "constructor");
  }
  // A method of an intermediate base class (it extends another class) called on a
  // runtime-typed receiver (`this.service?.downloadEInvoiceReport(doc)`) runs for
  // every subclass that inherits it: invoices, credits, stornos, ...
  for (const base of classes.values()) {
    if (!base.node.superClass) continue;
    for (const [name, fn] of base.methods) {
      if (!dynamicNames.has(name) || !reachFns.has(fn)) continue;
      for (const sub of classes.values()) {
        if (sub !== base && findMethod(sub, name, false)?.owner === base) run(fn, sub, base, false, name);
      }
    }
  }
  urlReferences(routes, names);
  const all = [...routes.values()];
  return all.filter((r) => !all.some((o) => o !== r && instanceOf(o, r)))
    .map((r) => ({
      method: r.method, path: pickNames(r), query: [...r.query].sort(), body: [...r.body].sort(),
      service: r.attr.service, fn: r.attr.fn, context: [...r.context].slice(0, 12),
    })).sort((a, b) => a.path.localeCompare(b.path) || a.method.localeCompare(b.method));
}

// API URLs built outside a request call: upload widget configs (`url: getApiPath() + "/documents/"`)
// and image sources (`getApiPath() + "/qr?text=..."`).
// shortcut: the method is guessed (POST when the path or the 120 chars before it say "upload", else
// GET); if a guess turns out wrong in the probe, follow the URL to the widget that sends it.
function urlReferences(routes, names) {
  for (const file of files.values()) {
    walk.full(file.ast, (node) => {
      if (node.type !== "BinaryExpression" && node.type !== "TemplateLiteral") return;
      if (node.parent?.type === "BinaryExpression" || node.parent?.type === "TemplateLiteral") return;
      const first = node.type === "BinaryExpression" ? leftmost(node) : node.expressions[0];
      if (!first || (propName(first.callee) !== "getApiPath" && propName(first) !== "CURRENT_API_PATH")) return;
      if (node.type === "TemplateLiteral" && node.quasis[0].value.cooked !== "") return;
      const call = node.parent?.type === "CallExpression" && node.parent.arguments.includes(node) ? node.parent : null;
      if (call && (HTTP[propName(call.callee)] || PRIM[propName(call.callee)])) return; // a request: done above
      let fn = enclosingFn(node);
      while (fn && fn.parent?.type !== "MethodDefinition" && enclosingFn(fn)) fn = enclosingFn(fn);
      const info = fn?.parent?.type === "MethodDefinition" ? classes.get(fn.parent.parent.parent) : null;
      if (!fn) return;
      const ctx = { fn, thisClass: info, owner: info, isStatic: !!fn.parent?.static, name: keyName(fn.parent?.key) ?? "?",
                    args: null, guard: new Set() };
      const before = file.src.slice(Math.max(0, node.start - 120), node.start);
      for (const v of evalStr(node, ctx) ?? []) {
        if (!v.s.startsWith(API)) continue;
        const rawPath = v.s.slice(API.length).split(/[?#]/)[0];
        if (!rawPath.startsWith("/")) continue;
        const method = /upload/i.test(rawPath) || /upload/i.test(before) ? "POST" : "GET";
        const frame = { cls: info, owner: info, name: ctx.name, fn };
        record(routes, { method, rawPath, query: new Set([...v.q, ...queryNames(v.s)]), body: [], frames: [frame] }, names);
      }
    });
  }
}

function leftmost(node) {
  while (node.type === "BinaryExpression") node = node.left;
  return node;
}

const PLACEHOLDER = /\{[^}]*\}/g;
const normalize = (p) => p.replace(PLACEHOLDER, "{}");

// `o` is `r` with a literal where `r` only has an entry method's parameter, and `o`
// went through that method: `r` is the method walked without its callers' arguments.
function instanceOf(o, r) {
  if (o.method !== r.method || ![...r.entries].some((f) => o.fns.has(f))) return false;
  const a = o.key.split("/");
  const b = r.key.split("/");
  if (a.length !== b.length) return false;
  let literal = false;
  for (let i = 0, k = 0; i < a.length; i++) {
    if (b[i] === "{}") {
      if (a[i] !== "{}") {
        if (!r.free[k]) return false;
        literal = true;
      }
      k++;
    } else if (a[i] !== b[i]) return false;
  }
  return literal;
}

// Placeholder names seen per position: a key-like name wins, then `id`, then the most frequent.
function pickNames(r) {
  let i = 0;
  return r.key.replace(/\{\}/g, () => {
    const seen = r.names[i++];
    const sorted = [...seen].sort((x, y) => y[1] - x[1] || x[0].localeCompare(y[0])).map(([n]) => n);
    const name = sorted.find((n) => /^(key|token|entity)$/.test(n)) ?? (seen.has("id") ? "id" : sorted[0]);
    return `{${name}}`;
  });
}

const cmp = (a, b) => {
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] < b[i] ? -1 : 1;
  return 0;
};

function record(routes, hit, names) {
  const { path: p, free } = cleanPath(hit.rawPath);
  // No literal segment at all, or a segment only partly known (`faktura{value}{value}`).
  if (!/\/[A-Za-z]/.test(p) || p.includes("{value}")) return;
  const norm = normalize(p);
  const key = `${hit.method} ${norm}`;
  let r = routes.get(key);
  if (!r) {
    r = {
      method: hit.method, key: norm, names: (p.match(PLACEHOLDER) ?? []).map(() => new Map()),
      query: new Set(), body: new Set(), context: new Set(), fns: new Set(), entries: new Set(),
      free: free.map(() => true), attr: null,
    };
    routes.set(key, r);
  }
  (p.match(PLACEHOLDER) ?? []).forEach((ph, i) => {
    const n = ph.slice(1, -1);
    r.names[i].set(n, (r.names[i].get(n) ?? 0) + 1);
  });
  hit.query.forEach((x) => r.query.add(x));
  hit.body.forEach((x) => r.body.add(x));
  // Attribute to the method that builds the URL: the request's frame, minus the frames
  // that only hand a URL parameter down (getList, getWithURL, postData, ...).
  const idx = Math.max(0, hit.frames.length - 1 - (hit.passThrough ?? 0));
  const frame = hit.frames[idx];
  const attr = {
    service: names.get(frame.cls) ?? (frame.cls ? "?" : `${frame.fn.file.name.replace(/\.js$/, "")}:${frame.name}`),
    fn: frame.name ?? "?", own: frame.owner === frame.cls, depth: hit.frames.length,
  };
  const fnId = (f) => `${f.fn.file.name}:${f.fn.start}`;
  hit.frames.forEach((f) => r.fns.add(fnId(f)));
  r.entries.add(fnId(hit.frames[0]));
  free.forEach((f, i) => { r.free[i] &&= f; });
  // Prefer a service's own method over an inherited one, then the shortest call chain.
  const rank = (a) => [a.own ? 0 : 1, a.depth, `${a.service}.${a.fn}`];
  if (!r.attr || cmp(rank(attr), rank(r.attr)) < 0) r.attr = attr;
  const entry = hit.frames[0];
  if (entry.cls?.selector) r.context.add(entry.cls.selector);
  for (const f of [frame, entry]) labelStrings(f.fn).forEach((s) => r.context.size < 24 && r.context.add(s));
}

// Assert-based self-check on a synthetic bundle: base-class routes only for the
// services they are called on, helper-built paths, filters and body fields.
function selfCheck() {
  const src = `var B=(()=>{class t{getData(r){return this.httpClient.get(It.CURRENT_API_PATH+r)}
    postData(r,i){return this.httpClient.post(It.CURRENT_API_PATH+r,i)}
    static{this.\\u0275fac=function(i){return new(i||t)(V(H))}}static{this.\\u0275prov=F({token:t})}}return t})();
    var S=class{constructor(e){this.backendService=e}getAll(e=[]){return this.getData(Q.addSearchFiltersToUrl(this.mainRouteUrl(),e))}
      getById(e){return this.getData(this.mainRouteUrl()+e)}getData(e){return this.backendService.getData(e)}};
    var W=(()=>{class n extends S{static{this.URL="/wrappers/"}mainRouteUrl(){return n.URL}
      byTeam(e){return this.getAll([new Q("teamId",e)])}url(e){return"/users/"+e+"/contractVersions"}
      preview(e,t){let o={validFrom:t};return this.backendService.postData(this.url(e)+"/leavePreview",o)}
      static{this.\\u0275fac=function(t){return new(t||n)(he(B))}}static{this.\\u0275prov=Le({token:n})}}return n})();
    var C=(()=>{class t{constructor(e){this.wrapperService=e}load(){this.wrapperService.getAll().subscribe()}
      static{this.\\u0275fac=function(i){return new(i||t)(l(W))}}}return t})();`;
  files.clear();
  classes.clear();
  injectCache.clear();
  parseFile("chunk-SELFTEST.js", src);
  const got = extract();
  const find = (m, p) => got.find((r) => r.method === m && r.path === p);
  const list = find("GET", "/wrappers/");
  const preview = find("POST", "/users/{id}/contractVersions/leavePreview");
  if (!list || !list.query.includes("teamId") || list.service !== "wrapperService") {
    throw new Error("self-check: GET /wrappers/ " + JSON.stringify(got));
  }
  if (!preview || preview.body.join() !== "validFrom") throw new Error("self-check: leavePreview " + JSON.stringify(got));
  if (got.some((r) => r.path.startsWith("/wrappers/{"))) throw new Error("self-check: uncalled getById emitted");
  files.clear();
  classes.clear();
  injectCache.clear();
  dynamicNames.clear();
  reaching.clear();
  Object.keys(PRIM).forEach((k) => reaching.add(k));
}

async function main() {
  selfCheck();
  const dir = bundleArg ? path.resolve(bundleArg) : await download();
  const names = fs.readdirSync(dir).filter((n) => FILE_NAME.test(n)).sort();
  for (const name of names) parseFile(name, fs.readFileSync(path.join(dir, name), "utf8"));
  const routes = extract();
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  fs.writeFileSync(OUT, JSON.stringify(routes, null, 1) + "\n");
  console.error(`${names.length} bundles, ${classes.size} classes, ${routes.length} method+route pairs -> ${OUT}`);
  // DISCOVER_UNRESOLVED=1: list request calls whose URL could not be worked out.
  if (process.env.DISCOVER_UNRESOLVED) {
    for (const file of files.values()) {
      walk.full(file.ast, (n) => {
        if (n.type === "CallExpression" && !resolved.has(n) && requestOf(n, { guard: new Set() })) {
          console.error(`unresolved ${file.name}:${n.start} ${file.src.slice(n.start, n.start + 140)}`);
        }
      });
    }
  }
}

await main();
