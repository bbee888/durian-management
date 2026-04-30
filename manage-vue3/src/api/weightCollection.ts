import request from './request'

// ==================== 榴莲重量采集 API ====================

export const weightCollectionApi = {
  // 品种字典
  getVarieties: () => request.get('/weight-collection/varieties'),
  createVariety: (data: { variety_name: string }) => request.post('/weight-collection/varieties', data),
  deleteVariety: (id: number) => request.delete(`/weight-collection/varieties/${id}`),

  // 等级字典
  getGrades: () => request.get('/weight-collection/grades'),
  createGrade: (data: { grade_name: string }) => request.post('/weight-collection/grades', data),
  deleteGrade: (id: number) => request.delete(`/weight-collection/grades/${id}`),

  // 车牌字典
  getLicensePlates: () => request.get('/weight-collection/license-plates'),
  createLicensePlate: (data: { license_plate: string }) => request.post('/weight-collection/license-plates', data),
  deleteLicensePlate: (id: number) => request.delete(`/weight-collection/license-plates/${id}`),

  // 采集记录
  getRecords: (params: { page?: number; size?: number; start_date?: string | null; end_date?: string | null; license_plate?: string | null; grade_id?: number | null }) =>
    request.get('/weight-collection/records', { params }),
  createRecord: (data: FormData | {
    receive_date: string
    license_plate: string
    variety_id: number
    grade_id: number
    total_weight: number
    photo_url?: string
  }) => request.post('/weight-collection/records', data),
  deleteRecord: (id: number) => request.delete(`/weight-collection/records/${id}`),
}

// 类型定义
export interface Variety {
  id: number
  user_id: number
  variety_name: string
  create_time?: string
}

export interface Grade {
  id: number
  user_id: number
  grade_name: string
  create_time?: string
}

export interface LicensePlate {
  id: number
  user_id: number
  license_plate: string
  create_time?: string
}

export interface WeightRecord {
  id: number
  user_id: number
  receive_date: string
  license_plate: string
  variety_id: number
  variety_name?: string
  grade_id: number
  grade_name?: string
  total_weight: number
  photo_url?: string
  create_time?: string
}
