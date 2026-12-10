/**
 * Sogand Luxury Beauty Salon & Academy (Gloss Dream)
 * Unified Frontend-to-Backend API Bridge
 * Gracefully supports Vite dev proxy (/api -> localhost:4000), Fastify full-stack origin,
 * and offline/headless node:test execution.
 */

const ADMIN_TOKEN_KEY = 'sogand_admin_token';
const USER_TOKEN_KEY = 'sogand_user_token';

function isHttpEnvironment() {
  if (typeof window === 'undefined' || typeof fetch !== 'function') return false;
  const proto = window.location?.protocol || '';
  return proto === 'http:' || proto === 'https:';
}

export function getApiBase() {
  if (typeof window === 'undefined') return 'http://127.0.0.1:4000';
  if (window.SOGAND_API_BASE) return String(window.SOGAND_API_BASE).replace(/\/$/, '');
  try {
    const custom = localStorage.getItem('sogand_api_base');
    if (custom) return custom.replace(/\/$/, '');
  } catch { /* ignore */ }
  return isHttpEnvironment() ? '' : 'http://127.0.0.1:4000';
}

export function getStoredToken(prefer = 'auto') {
  try {
    if (typeof localStorage === 'undefined') return '';
    if (prefer === 'admin') return localStorage.getItem(ADMIN_TOKEN_KEY) || '';
    if (prefer === 'user') return localStorage.getItem(USER_TOKEN_KEY) || '';
    return localStorage.getItem(ADMIN_TOKEN_KEY) || localStorage.getItem(USER_TOKEN_KEY) || '';
  } catch {
    return '';
  }
}

export function setAdminToken(token) {
  try {
    if (typeof localStorage !== 'undefined') {
      if (token) localStorage.setItem(ADMIN_TOKEN_KEY, token);
      else localStorage.removeItem(ADMIN_TOKEN_KEY);
    }
  } catch { /* ignore */ }
}

export function setUserToken(token) {
  try {
    if (typeof localStorage !== 'undefined') {
      if (token) localStorage.setItem(USER_TOKEN_KEY, token);
      else localStorage.removeItem(USER_TOKEN_KEY);
    }
  } catch { /* ignore */ }
}

export async function apiRequest(path, options = {}) {
  if (typeof fetch !== 'function' || (!isHttpEnvironment() && !options.forceInOffline)) {
    return { ok: false, offline: true, error: { code: 'OFFLINE', message: 'Offline mode' } };
  }

  const {
    method = 'GET',
    body,
    token,
    authMode = 'auto',
    timeoutMs = 5000,
    headers = {}
  } = options;

  const url = `${getApiBase()}${path}`;
  const reqHeaders = { ...headers };
  const resolvedToken = token !== undefined ? token : getStoredToken(authMode);
  if (resolvedToken) {
    reqHeaders.Authorization = `Bearer ${resolvedToken}`;
  }

  let fetchBody;
  if (body instanceof FormData) {
    fetchBody = body;
  } else if (body !== undefined) {
    reqHeaders['Content-Type'] = 'application/json';
    fetchBody = JSON.stringify(body);
  }

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);

  try {
    const res = await fetch(url, {
      method,
      headers: reqHeaders,
      body: fetchBody,
      signal: controller.signal
    });
    clearTimeout(timer);

    const contentType = res.headers.get('content-type') || '';
    const payload = contentType.includes('application/json') ? await res.json() : await res.text();

    if (!res.ok) {
      const errObj = typeof payload === 'object' && payload?.error
        ? payload.error
        : { code: `HTTP_${res.status}`, message: res.statusText || 'خطا در ارتباط با سرور' };
      return { ok: false, status: res.status, error: errObj };
    }

    return typeof payload === 'object' && payload !== null && 'ok' in payload
      ? payload
      : { ok: true, status: res.status, data: payload };
  } catch (err) {
    clearTimeout(timer);
    return {
      ok: false,
      offline: true,
      error: { code: 'NETWORK_ERROR', message: err?.message || 'عدم دسترسی به سرور' }
    };
  }
}

export async function uploadFileToServer(file) {
  if (!file || typeof FormData === 'undefined') return null;
  const form = new FormData();
  form.append('file', file);
  const res = await apiRequest('/api/v1/uploads', {
    method: 'POST',
    body: form,
    timeoutMs: 12000
  });
  return res.ok ? res.data : null;
}

export const SogandAPI = {
  isHttpEnvironment,
  getApiBase,
  getStoredToken,
  setAdminToken,
  setUserToken,
  request: apiRequest,
  uploadFile: uploadFileToServer,

  // Health & Config
  getHealth: () => apiRequest('/api/v1/health'),

  // Public CMS & Catalog
  getCmsConfig: () => apiRequest('/api/v1/cms/config'),
  saveCmsConfig: (cfg) => apiRequest('/api/v1/cms/config', { method: 'PUT', body: cfg, authMode: 'admin' }),
  getServices: () => apiRequest('/api/v1/services'),
  getProducts: () => apiRequest('/api/v1/products'),
  validatePromo: (code, subtotal) => apiRequest('/api/v1/promos/validate', { method: 'POST', body: { code, subtotal } }),

  // Auth
  requestOtp: (mobile) => apiRequest('/api/v1/auth/otp/request', { method: 'POST', body: { mobile } }),
  verifyOtp: (mobile, code) => apiRequest('/api/v1/auth/otp/verify', { method: 'POST', body: { mobile, code } }),
  registerUser: (data) => apiRequest('/api/v1/auth/register', { method: 'POST', body: data }),
  adminLogin: (username, password) => apiRequest('/api/v1/auth/admin/login', { method: 'POST', body: { username, password } }),
  changeAdminPassword: (currentPassword, newPassword) => apiRequest('/api/v1/auth/admin/change-password', { method: 'POST', body: { currentPassword, newPassword }, authMode: 'admin' }),
  recoverAdminPassword: (usernameOrMobile) => apiRequest('/api/v1/auth/admin/recover-password', { method: 'POST', body: { usernameOrMobile } }),

  // Appointments & Orders & Academy & Leads
  checkAvailability: (date, staffId) => apiRequest(`/api/v1/appointments/availability?date=${encodeURIComponent(date)}${staffId ? `&staffId=${encodeURIComponent(staffId)}` : ''}`),
  createAppointment: (payload) => apiRequest('/api/v1/appointments', { method: 'POST', body: payload }),
  checkoutOrder: (payload) => apiRequest('/api/v1/orders/checkout', { method: 'POST', body: payload }),
  initiatePayment: (payload) => apiRequest('/api/v1/payments/initiate', { method: 'POST', body: payload }),
  getPaymentReceipt: (trackingCode) => apiRequest(`/api/v1/payments/receipt/${encodeURIComponent(trackingCode)}`),
  getAdminSmsStatus: () => apiRequest('/api/v1/admin/sms/status', { authMode: 'admin' }),
  sendAdminTestSms: (mobile) => apiRequest('/api/v1/admin/sms/test', { method: 'POST', body: { mobile }, authMode: 'admin' }),
  getAdminPaymentsStatus: () => apiRequest('/api/v1/admin/payments', { authMode: 'admin' }),
  submitReview: (payload) => apiRequest('/api/v1/cms/reviews', { method: 'POST', body: payload }),
  submitLead: (type, payload) => apiRequest(`/api/v1/leads/${type}`, { method: 'POST', body: payload }),
  getWorkshopSeats: (sessionKey = 'default') => apiRequest(`/api/v1/academy/workshops/seats?sessionKey=${encodeURIComponent(sessionKey)}`),
  bookWorkshopSeat: (payload) => apiRequest('/api/v1/academy/workshops/bookings', { method: 'POST', body: payload }),
  submitExam: (payload) => apiRequest('/api/v1/academy/exams/submit', { method: 'POST', body: payload }),
  verifyCertificate: (serial) => apiRequest(`/api/v1/academy/certificates/${encodeURIComponent(serial)}`)
};

if (typeof window !== 'undefined') {
  window.SogandAPI = SogandAPI;
}
