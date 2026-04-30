import api from './request';

export interface CostGrade {
  id?: number;
  main_id?: number;
  grade_name: string;
  pieces: number;
  single_weight_kg: number;
  buy_price_thb: number;
  total_weight_kg?: number;
  total_buy_price_thb?: number;  // 收果总价
  factory_unit_cost_cny?: number;
  factory_unit_price_cny?: number;
  domestic_actual_weight_kg?: number;
  actual_unit_price_cny?: number;
}

export interface CostExpense {
  id?: number;
  main_id?: number;
  expense_type: 1 | 2;
  expense_name: string;
  unit_price_thb?: number;
  quantity?: number;
  amount_thb?: number;
  amount_cny: number;
  remark?: string;
}

export interface CostMain {
  id?: number;
  user_id?: number;
  cost_name: string;
  exchange_rate: number;
  total_pieces?: number;
  total_weight_kg?: number;
  thai_expense_total_thb?: number;
  thai_expense_total_cny?: number;
  china_expense_total_cny?: number;
  total_cost_cny?: number;
  cost_per_kg_cny?: number;
  status?: 0 | 1;
  create_at?: string;
  grades?: CostGrade[];
  expenses?: CostExpense[];
}

interface ApiResponse<T> {
  code: number;
  data: T;
  message: string;
}

export const costAccountingApi = {
  getList: async () => {
    const response = await api.get<ApiResponse<CostMain[]>>('/cost-accounting/');
    return response.data;
  },

  getById: async (id: number) => {
    const response = await api.get<ApiResponse<CostMain>>(`/cost-accounting/${id}`);
    return response.data;
  },

  create: async (data: Partial<CostMain>) => {
    const response = await api.post<ApiResponse<CostMain>>('/cost-accounting/', data);
    return response.data;
  },

  update: async (id: number, data: Partial<CostMain>) => {
    const response = await api.put<ApiResponse<CostMain>>(`/cost-accounting/${id}`, data);
    return response.data;
  },

  delete: async (id: number) => {
    const response = await api.delete<ApiResponse<void>>(`/cost-accounting/${id}`);
    return response.data;
  },

  submit: async (id: number) => {
    const response = await api.post<ApiResponse<void>>(`/cost-accounting/${id}/submit`);
    return response.data;
  },

  addGrade: async (mainId: number, data: Partial<CostGrade>) => {
    const response = await api.post<ApiResponse<CostGrade>>(`/cost-accounting/${mainId}/grades`, data);
    return response.data;
  },

  updateGrade: async (mainId: number, gradeId: number, data: Partial<CostGrade>) => {
    const response = await api.put<ApiResponse<CostGrade>>(`/cost-accounting/${mainId}/grades/${gradeId}`, data);
    return response.data;
  },

  deleteGrade: async (mainId: number, gradeId: number) => {
    const response = await api.delete<ApiResponse<void>>(`/cost-accounting/${mainId}/grades/${gradeId}`);
    return response.data;
  },

  addExpense: async (mainId: number, data: Partial<CostExpense>) => {
    const response = await api.post<ApiResponse<CostExpense>>(`/cost-accounting/${mainId}/expenses`, data);
    return response.data;
  },

  updateExpense: async (mainId: number, expenseId: number, data: Partial<CostExpense>) => {
    const response = await api.put<ApiResponse<CostExpense>>(`/cost-accounting/${mainId}/expenses/${expenseId}`, data);
    return response.data;
  },

  deleteExpense: async (mainId: number, expenseId: number) => {
    const response = await api.delete<ApiResponse<void>>(`/cost-accounting/${mainId}/expenses/${expenseId}`);
    return response.data;
  },
};
