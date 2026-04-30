import apiService from './request';

interface DurianItem {
  id: string;
  grade: string;
  weight: string;
  origin: string;
  create_time: Date;
  packed_time: Date;
}

// 库存相关API
export const durianApi = {
  // 获取所有榴莲带分页 /durian/list
  getAllDurian: (params?: { page?: number; limit?: number }) => apiService.get<DurianItem[]>(
    '/durian/list',
    { params }
  ),
  // 获取库存列表
  getDurian: () => apiService.get<DurianItem[]>('/durian'),

  // 添加新榴莲
  addDurian: (data: { number: string; weight: string }) =>
    apiService.post<DurianItem>('/durian', data),

  // 更新榴莲状态
  updateDurianStatus: (id: string, status: string) =>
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
