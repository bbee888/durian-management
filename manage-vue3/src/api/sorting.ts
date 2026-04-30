import apiService from './request';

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
