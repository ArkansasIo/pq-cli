/* Auto Battle browser API client. Offline game mode remains independent. */
(function (root) {
  "use strict";
  const TOKEN_KEY = "autobattle.session.token";
  let baseUrl = String(root.AUTOBATTLE_API_BASE || (root.document && root.document.querySelector('meta[name="autobattle-api-base"]')?.content) || "").trim();
  function token() { try { return root.sessionStorage.getItem(TOKEN_KEY) || ""; } catch (_) { return ""; } }
  function saveToken(value) { try { if (value) root.sessionStorage.setItem(TOKEN_KEY, value); else root.sessionStorage.removeItem(TOKEN_KEY); } catch (_) {} }
  async function request(path, options) {
    options = options || {};
    if (!baseUrl) throw new Error("Auto Battle API base URL is not configured.");
    const headers = { "Accept": "application/json", ...(options.body ? {"Content-Type":"application/json"} : {}), ...(token() ? {"Authorization":"Bearer "+token()} : {}), ...(options.headers || {}) };
    const response = await fetch(baseUrl.replace(/\/$/, "") + path, { method: options.method || "GET", headers, body: options.body === undefined ? undefined : JSON.stringify(options.body), credentials: "same-origin" });
    const payload = await response.json().catch(() => ({}));
    if (!response.ok) { const error = new Error(payload.message || payload.detail || ("API request failed ("+response.status+")")); error.status = response.status; error.payload = payload; throw error; }
    return payload;
  }
  const api = {
    configure: function (options) { baseUrl = String(options && options.baseUrl || "").trim(); return baseUrl; },
    isConfigured: function () { return Boolean(baseUrl); },
    request,
    register: async function (username,password) { return request("/v1/auth/register",{method:"POST",body:{username,password}}); },
    login: async function (username,password) { const result = await request("/v1/auth/login",{method:"POST",body:{username,password}}); if(result.token) saveToken(result.token); return result; },
    logout: async function () { try { return await request("/v1/auth/logout",{method:"POST",body:{token:token()}}); } finally { saveToken(""); } },
    characters: function () { return request("/v1/characters"); },
    createCharacter: function (data) { return request("/v1/characters",{method:"POST",body:data}); },
    getCharacter: function (id) { return request("/v1/characters/"+encodeURIComponent(id)); },
    grantXP: function (id,amount) { return request("/v1/characters/"+encodeURIComponent(id)+"/grant-xp",{method:"POST",body:{amount}}); }
  };
  root.AutoBattleAPI = api;
})(typeof window !== "undefined" ? window : globalThis);
