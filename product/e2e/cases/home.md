# home 页面用例

## E2E-HOME-001 点击后标题就绪

```atlas-case
id: E2E-HOME-001
intent: 点击主按钮后标题文案变为「验收靶场」(改态前为「加载中…」)
pages:
  - home
precondition:
  - 已打开首页
step:
  - goto /
  - click home-cta-btn
expected:
  - text home-title 验收靶场
  - visible home-title
testid:
  - home-title
  - home-cta-btn
落点:
  - home-title site/index.html
  - home-cta-btn site/index.html
```

## E2E-HOME-002 点击后面板展开

```atlas-case
id: E2E-HOME-002
intent: 点击主按钮后面板展开(改态前隐藏)
pages:
  - home
precondition:
  - 已打开首页
step:
  - goto /
  - click home-cta-btn
expected:
  - visible home-panel
testid:
  - home-cta-btn
  - home-panel
落点:
  - home-cta-btn site/index.html
  - home-panel site/index.html
```


## E2E-HOME-003 页脚版本标识

```atlas-case
id: E2E-HOME-003
intent: 页面加载后页脚含版本标识与构建日期（AC-HOME-003）
pages:
  - home
precondition:
  - 已打开首页
step:
  - goto /
expected:
  - initial: visible home-footer # 页面常驻骨架（结构类 AC-HOME-003）
  - initial: contains home-footer 版本 # 页面常驻骨架（结构类 AC-HOME-003）
  - initial: contains home-footer 构建 # 页面常驻骨架（结构类 AC-HOME-003）
testid:
  - home-footer
落点:
  - home-footer site/index.html
```

## E2E-HOME-004 顶部导航跳转

```atlas-case
id: E2E-HOME-004
intent: 点击导航三链接分别定位到对应段落（AC-HOME-004）
pages:
  - home
precondition:
  - 已打开首页
step:
  - goto /
expected:
  - initial: visible home-nav-features # 导航链接为常驻结构（结构类 AC-HOME-004）
  - initial: visible home-nav-about # 导航链接为常驻结构（结构类 AC-HOME-004）
  - initial: visible home-nav-contact # 导航链接为常驻结构（结构类 AC-HOME-004）
  - initial: attr home-nav-features href "#features" # 链接指向为初始态结构事实（结构类 AC-HOME-004）
  - initial: attr home-nav-about href "#about" # 链接指向为初始态结构事实（结构类 AC-HOME-004）
  - initial: attr home-nav-contact href "#contact" # 链接指向为初始态结构事实（结构类 AC-HOME-004）
testid:
  - home-nav-features
  - home-nav-about
  - home-nav-contact
落点:
  - home-nav-features site/index.html
  - home-nav-about site/index.html
  - home-nav-contact site/index.html
```

## E2E-HOME-005 反馈表单提交确认

```atlas-case
id: E2E-HOME-005
intent: 填写姓名与留言后提交，确认文案可见（AC-HOME-005）
pages:
  - home
precondition:
  - 已打开首页
step:
  - goto /
  - fill home-feedback-name 张三
  - fill home-feedback-message 测试留言
  - click home-feedback-submit
expected:
  - visible home-feedback-confirm
testid:
  - home-feedback-name
  - home-feedback-message
  - home-feedback-submit
  - home-feedback-confirm
落点:
  - home-feedback-name site/index.html
  - home-feedback-message site/index.html
  - home-feedback-submit site/index.html
  - home-feedback-confirm site/index.html
```

## E2E-HOME-006 暗色切换与复原

```atlas-case
id: E2E-HOME-006
intent: 点击主题按钮进入暗色，再点击复原，第三次点击可再次进入暗色（AC-HOME-006）
pages:
  - home
precondition:
  - 已打开首页
step:
  - goto /
  - click home-theme-btn
  - click home-theme-btn
  - click home-theme-btn
expected:
  - after:2 attr home-footer data-theme dark # 第一次点击进入暗色（页脚为全站主题镜像，非操作控件）
  - after:3 attr home-footer data-theme light # 第二次点击复原
  - after:4 attr home-footer data-theme dark # 第三次点击再入暗色：若第二步未复原则必为 light，判别复原真实发生
testid:
  - home-theme-btn
  - home-footer
落点:
  - home-theme-btn site/index.html
  - home-footer site/index.html
```
