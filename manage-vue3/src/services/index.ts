import apiService from './api';

interface DurianItem {
  id: string;
  grade: string;
  weight: string;
  origin: string;
  create_time: Date;
  packed_time: Date;
}

//库存相关API
export const durianApi = {
  // 获取所有榴莲带分页 /durian/all
  getAllDurian: (params?: { page?: number; limit?: number }) => apiService.get<DurianItem[]>(
    '/durian/all',
    { params }
  ),
  // 获取库存列表
  getDurian: () => apiService.get<DurianItem[]>('/durian'),

  // 添加新榴莲
  addDurian: (data: { number: string; weight: string }) =>
    apiService.post<DurianItem>('/durian', data),

  // 更新榴莲状态
  updateDurianStatus: (id: string, status: DurianItem['status']) =>
    apiService.patch<DurianItem>(`/durian/${id}/status`, { status }),

  // 删除榴莲
  deleteDurian: (id: string) => apiService.delete(`/durian/${id}`),

  //搜索库存
  searchDurian: (query: string) => apiService.get<DurianItem[]>(`/durian/search?q=${query}`),

  // 下载excel模板
  downloadTemplate: () => apiService.get('/durian/template', { responseType: 'blob' }),

  // 上传excel文件
  uploadExcel: (file: File) => {
    return apiService.post<any>('/durian/upload', file, {})
  }
};

// 用户相关API
export const userApi = {
  // 用户登录
  login: (credentials: { email: string; password: string }) =>
    apiService.post<{ token: string; user: any }>('/auth/login', credentials),

  // 获取用户信息
  getProfile: () => apiService.get<any>('/auth/profile'),

  // 更新用户信息
  updateProfile: (data: any) => apiService.put<any>('/auth/profile', data),

  // 用户登出
  logout: () => apiService.post('/auth/logout'),
};

// 分类记录相关API
export const sortingApi = {
  // 开始分类
  startSorting: (data: { durianId: string }) => apiService.post<any>('/sorting/start', data),

  //完成分类
  completeSorting: (id: string, result: any) =>
    apiService.post<any>(`/sorting/${id}/complete`, result),

  // 获取分类历史
  getHistory: (params?: { page?: number; limit?: number }) =>
    apiService.get<any[]>('/sorting/history', { params }),

  // 获取分类统计
  getStatistics: () => apiService.get<any>('/sorting/statistics'),
};

//导出所有API
export default {
  durian: durianApi,
  user: userApi,
  sorting: sortingApi,
};
