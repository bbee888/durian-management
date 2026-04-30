// 统一导出所有API模块
export { durianApi } from './durian';
export { userApi } from './user';
export { sortingApi } from './sorting';
export { batchApi } from './batch';
export { costAccountingApi } from './costAccounting';
export type { CostMain, CostGrade, CostExpense } from './costAccounting';
export { weightCollectionApi } from './weightCollection';
export type { Variety, Grade, LicensePlate, WeightRecord } from './weightCollection';

// 默认导出：所有API模块聚合
import { durianApi } from './durian';
import { userApi } from './user';
import { sortingApi } from './sorting';
import { batchApi } from './batch';
import { costAccountingApi } from './costAccounting';
import { weightCollectionApi } from './weightCollection';

export default {
  durian: durianApi,
  user: userApi,
  sorting: sortingApi,
  batch: batchApi,
  costAccounting: costAccountingApi,
  weightCollection: weightCollectionApi,
};
