import NProgress from 'nprogress';
import 'nprogress/nprogress.css';

//配置NProgress
NProgress.configure({
  minimum: 0.1,
  easing: 'ease',
  speed: 800,
  showSpinner: false,
  trickleSpeed: 200,
  parent: 'body',
});

// 自定义样式
const style = document.createElement('style');
style.textContent = `
  #nprogress .bar {
    background: #49ec13 !important;
    height: 3px !important;
  }
  #nprogress .peg {
    box-shadow: 0 0 10px #49ec13, 0 0 5px #49ec13 !important;
  }
`;
document.head.appendChild(style);

export default NProgress;
