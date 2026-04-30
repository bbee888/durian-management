import apiService from './request';

// 批次相关API
export const batchApi = {
  // 获取批次列表
  getBatchList: (params?: { page?: number; size?: number; status?: number | null; start_time?: string; end_time?: string }) =>
    apiService.get<any>('/batch/list', { params }),

  // 获取所有批次（不分页）
  getAllBatches: (params?: { status?: number | null }) =>
    apiService.get<any>('/batch/all', { params }),

  // 获取批次详情
  getBatchDetail: (id: number) =>
    apiService.get<any>(`/batch/detail/${id}`),

  // 创建批次
  createBatch: (data: { batch_no?: string; fruit_type?: string; origin?: string }) =>
    apiService.post<any>('/batch/create', data),

  // 创建批次并上传Excel
  createBatchWithExcel: (data: { fruit_type: string; origin: string }, file: File) => {
    const formData = new FormData()
    formData.append('fruit_type', data.fruit_type)
    formData.append('origin', data.origin)
    formData.append('file', file)

    // 删除默认的 Content-Type，让 axios 根据 FormData 自动设置 multipart/form-data
    return apiService.post<any>('/batch/create-with-excel', formData, {
      headers: {
        'Content-Type': undefined  // 删除默认的 application/json
      }
    })
  },

  // 更新批次
  updateBatch: (id: number, data: { batch_no?: string; fruit_type?: string; origin?: string; status?: number }) =>
    apiService.put<any>(`/batch/update/${id}`, data),

  // 删除批次
  deleteBatch: (ids: number[]) =>
    apiService.post<any>('/batch/delete', { ids }),

  // 归档批次
  archiveBatch: (id: number) =>
    apiService.post<any>(`/batch/archive/${id}`),

  // 完成批次
  completeBatch: (id: number) =>
    apiService.post<any>(`/batch/complete/${id}`),

  // 装箱匹配
  packingMatch: (data: any) =>
    apiService.post<any>('/packing/match', data),
};
