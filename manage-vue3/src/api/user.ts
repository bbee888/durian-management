import apiService from './request';

// 用户相关API
export const userApi = {
  // 用户注册
  register: (credentials: { username: string; phone: string; password: string; company_name?: string; verification_code?: string }) =>
    apiService.post('/public/register', credentials) as unknown as Promise<{ code: number; message: string; data: any }>,

  // 用户登录
  login: (credentials: { phone?: string; username?: string; password: string }) =>
    apiService.post('/public/login', credentials) as unknown as Promise<{ code: number; message: string; data: any }>,

  // 获取验证码
  getVerificationCode: (phone: string) =>
    apiService.get(`/public/get-code`, { params: { phone } }) as unknown as Promise<{ code: number; message: string; data: any }>,

  // 获取用户信息
  getProfile: () => apiService.get('/merchant/info') as unknown as Promise<any>,

  // 更新用户信息
  updateProfile: (data: any) => apiService.post('/merchant/update', data),

  // 修改密码
  changePassword: (data: { old_pwd: string; new_pwd: string }) =>
    apiService.post<any>('/merchant/change-pwd', data),

  // 用户登出
  logout: () => apiService.post('/auth/logout'),

  // 消息相关
  getMessages: (params?: { page?: number; size?: number; only_unread?: boolean }) =>
    apiService.get<any>('/merchant/messages', { params }),

  getMessageDetail: (messageId: number) =>
    apiService.get<any>(`/merchant/messages/${messageId}`),

  markMessageAsRead: (messageId: number) =>
    apiService.post<any>(`/merchant/messages/${messageId}/read`, {}),

  markAllAsRead: () =>
    apiService.post<any>('/merchant/messages/mark-all-read', {}),

  // 数据字典相关
  getDicts: (type?: string) =>
    apiService.get<any>('/public/dicts', { params: { type } }),
};
