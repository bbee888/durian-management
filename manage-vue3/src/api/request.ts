import { useAppStore } from '@/stores/app';
import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse } from 'axios';

class ApiService {
  private axiosInstance: AxiosInstance;

  constructor() {
    this.axiosInstance = axios.create({
      baseURL: import.meta.env.VITE_API_BASE_URL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
      },
      withCredentials: true,
    });

    this.setupInterceptors();
  }

  private setupInterceptors() {
    // 请求拦截器
    this.axiosInstance.interceptors.request.use(
      config => {
        // 设置加载状态
        const appStore = useAppStore();
        appStore.setLoading(true);

        // 添加认证token
        const token = localStorage.getItem('auth-token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }

        // 上传 FormData 时移除默认 Content-Type，让浏览器自动设置 multipart/form-data + boundary
        if (config.data instanceof FormData) {
          delete config.headers['Content-Type'];
        }

        return config;
      },
      error => {
        const appStore = useAppStore();
        appStore.setLoading(false);
        return Promise.reject(error);
      }
    );

    //响应拦截器
    this.axiosInstance.interceptors.response.use(
      (response: AxiosResponse) => {
        const appStore = useAppStore();
        appStore.setLoading(false);
        return response.data;
      },
      error => {
        const appStore = useAppStore();
        appStore.setLoading(false);

        //统一错误处理
        if (error.response) {
          const { status, data } = error.response;
          switch (status) {
            case 401:
              appStore.addNotification('认证失败，请重新登录', 'error');
              localStorage.removeItem('auth-token');
              localStorage.removeItem('user-info');
              setTimeout(() => {
                if (window.location.pathname !== '/login') {
                  window.location.href = '/login';
                }
              }, 100);
              break;
            case 403:
              const detail = data?.detail || '权限不足';
              if (detail.includes('禁用') || detail.includes('账号')) {
                appStore.addNotification(detail, 'error');
                localStorage.removeItem('auth-token');
                localStorage.removeItem('user-info');
                setTimeout(() => {
                  if (window.location.pathname !== '/login') {
                    window.location.href = '/login';
                  }
                }, 100);
              } else {
                appStore.addNotification('权限不足', 'error');
              }
              break;
            case 404:
              appStore.addNotification('请求的资源不存在', 'error');
              break;
            case 500:
              appStore.addNotification('服务器内部错误', 'error');
              break;
            default:
              appStore.addNotification(data?.message || '请求失败', 'error');
          }
        } else if (error.request) {
          appStore.addNotification('网络连接失败', 'error');
        } else {
          appStore.addNotification('请求配置错误', 'error');
        }

        return Promise.reject(error);
      }
    );
  }

  // GET请求
  public get<T = any>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.axiosInstance.get<T>(url, config);
  }

  // POST请求
  public post<T = any>(
    url: string,
    data?: any,
    config?: AxiosRequestConfig
  ): Promise<AxiosResponse<T>> {
    return this.axiosInstance.post<T>(url, data, config);
  }

  // PUT请求
  public put<T = any>(
    url: string,
    data?: any,
    config?: AxiosRequestConfig
  ): Promise<AxiosResponse<T>> {
    return this.axiosInstance.put<T>(url, data, config);
  }

  // DELETE请求
  public delete<T = any>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.axiosInstance.delete<T>(url, config);
  }

  // PATCH请求
  public patch<T = any>(
    url: string,
    data?: any,
    config?: AxiosRequestConfig
  ): Promise<AxiosResponse<T>> {
    return this.axiosInstance.patch<T>(url, data, config);
  }
}

// 创建API实例
const apiService = new ApiService();

export default apiService;

//导出常用的请求方法
export const { get, post, put, delete: del, patch } = apiService;
