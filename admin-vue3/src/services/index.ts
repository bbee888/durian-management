import axios, { type AxiosRequestConfig, type AxiosInstance } from 'axios'
import { ElMessage } from 'element-plus'

// 生产环境使用环境变量中的 API 地址，开发环境使用代理
declare const __API_BASE_URL__: string
const apiBaseUrl = typeof __API_BASE_URL__ !== 'undefined' ? __API_BASE_URL__ : '/api'

// 原始 axios 实例（用于拦截器配置）
const axiosInstance = axios.create({
  baseURL: apiBaseUrl,
  timeout: 30000
})

// 请求拦截器
axiosInstance.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('admin_token')
    console.log('[DEBUG] Request token:', token)
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器
axiosInstance.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    console.log('[DEBUG] Response error:', error)
    console.log('[DEBUG] Response status:', error.response?.status)
    console.log('[DEBUG] Response data:', error.response?.data)

    // 如果是401错误（未登录或token过期）
    if (error.response?.status === 401) {
      const currentPath = window.location.pathname
      // 如果当前不在登录页面，才进行重定向
      if (currentPath !== '/login') {
        ElMessage.error('登录已过期，请重新登录')
        localStorage.removeItem('admin_token')
        localStorage.removeItem('admin_info')
        // 使用Vue Router重定向，而不是页面刷新
        window.location.href = '/login'
      }
    } else {
      ElMessage.error(error.response?.data?.detail || '请求失败')
    }
    return Promise.reject(error)
  }
)

// 类型化的 API 请求方法（响应拦截器已解包 response.data）
const request = {
  get: <T = any>(url: string, config?: AxiosRequestConfig): Promise<T> =>
    axiosInstance.get(url, config) as Promise<T>,
  post: <T = any>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T> =>
    axiosInstance.post(url, data, config) as Promise<T>,
  put: <T = any>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T> =>
    axiosInstance.put(url, data, config) as Promise<T>,
  delete: <T = any>(url: string, config?: AxiosRequestConfig): Promise<T> =>
    axiosInstance.delete(url, config) as Promise<T>,
}

export const adminApi = {
  // 登录
  login: (username: string, password: string) => {
    const formData = new FormData()
    formData.append('username', username)
    formData.append('password', password)
    return request.post('/admin/login', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
  },

  // 获取当前管理员信息
  getCurrentAdmin: () => request.get('/admin/me'),

  // 仪表盘统计
  getStats: () => request.get('/admin/stats'),

  // 管理员管理
  getAdmins: () => request.get('/admin/admins'),
  createAdmin: (data: any) => request.post('/admin/admins', data),
  updateAdmin: (id: number, data: any) => request.put(`/admin/admins/${id}`, data),
  deleteAdmin: (id: number) => request.delete(`/admin/admins/${id}`),

  // 角色管理
  getRoles: () => request.get('/admin/roles'),
  getRolePermissions: (roleId: number) => request.get(`/admin/roles/${roleId}/permissions`),
  updateRolePermissions: (roleId: number, permissionIds: number[]) =>
    request.put(`/admin/roles/${roleId}/permissions`, permissionIds),

  // 权限管理
  getPermissions: () => request.get('/admin/permissions'),
  getPermissionCategories: () => request.get('/admin/permissions/categories'),

  // 字典管理
  getDicts: (type?: string) => request.get('/admin/dicts', { params: { type } }),
  getDictTypes: () => request.get('/admin/dicts/types'),
  createDict: (data: any) => request.post('/admin/dicts', data),
  updateDict: (id: number, data: any) => request.put(`/admin/dicts/${id}`, data),
  deleteDict: (id: number) => request.delete(`/admin/dicts/${id}`),

  // 套餐管理
  getPlans: (is_active?: boolean) => request.get('/admin/plans', { params: { is_active } }),
  createPlan: (data: any) => request.post('/admin/plans', data),
  updatePlan: (id: number, data: any) => request.put(`/admin/plans/${id}`, data),
  deletePlan: (id: number) => request.delete(`/admin/plans/${id}`),

  // 用户管理
  getUsers: (params: any) => request.get('/admin/users', { params }),
  createUser: (data: any) => request.post('/admin/users', data),
  updateUser: (id: number, data: any) => request.put(`/admin/users/${id}`, data),
  updateUserStatus: (userId: number, status: number) =>
    request.put(`/admin/users/${userId}/status`, { account_status: status }),
  updateUserSubscription: (userId: number, data: any) =>
    request.put(`/admin/users/${userId}/subscription`, data),

  // 消息管理
  getMessages: (params: any) => request.get('/admin/messages', { params }),
  createMessage: (data: any) => request.post('/admin/messages', data),
  deleteMessage: (id: number) => request.delete(`/admin/messages/${id}`),

  // 操作日志
  getLogs: (params: any) => request.get('/admin/logs', { params }),

  // ==================== 成本核算管理 ====================
  // 成本核算列表（分页）
  getCostAccountingList: (params: { page?: number; size?: number; start_date?: string; end_date?: string; keyword?: string }) =>
    request.get('/admin/cost-accounting', { params }),

  // 成本核算详情
  getCostAccountingById: (id: number) => request.get(`/admin/cost-accounting/${id}`),

  // 成本核算删除
  deleteCostAccounting: (id: number) => request.delete(`/admin/cost-accounting/${id}`),

  // ==================== 重量采集管理 ====================
  // 重量采集列表（分页）
  getWeightCollectionList: (params: { page?: number; size?: number; start_date?: string; end_date?: string; user_id?: number }) =>
    request.get('/admin/weight-collection', { params }),

  // 重量采集详情
  getWeightCollectionById: (id: number) => request.get(`/admin/weight-collection/${id}`),

  // 重量采集删除
  deleteWeightCollection: (id: number) => request.delete(`/admin/weight-collection/${id}`),

  // ==================== 榴莲批次管理 ====================
  // 榴莲批次列表（分页）
  getDurianBatchList: (params: { page?: number; size?: number; origin?: string; fruit_type?: string; status?: number; start_date?: string; end_date?: string; user_id?: number }) =>
    request.get('/admin/durian-batches', { params }),

  // 榴莲批次详情
  getDurianBatchById: (id: number) => request.get(`/admin/durian-batches/${id}`),

  // 榴莲批次删除
  deleteDurianBatch: (id: number) => request.delete(`/admin/durian-batches/${id}`),

  // 榴莲批次产地选项
  getDurianBatchOrigins: () => request.get('/admin/durian-batches/origins'),
}
