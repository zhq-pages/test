# 7天循环时段打卡系统实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将现有的单页面时段打卡系统升级为7天循环模式，支持每天独立配置多个时段，显示当天打卡统计。

**Architecture:** 采用单文件架构（HTML + 内联 CSS/JS），使用双栏导航布局。左侧为周导航（周一到周日），右侧为时段列表。数据保存在浏览器本地存储，按日期存储打卡记录，按周循环存储排班配置。

**Tech Stack:** HTML5, Tailwind CSS (CDN), Vanilla JavaScript, LocalStorage API

---

## 文件结构

**修改文件：**
- `time-period-attendance.html` - 主要原型文件（完全重构）

**职责划分：**
- HTML 结构：页面布局、导航、卡片、弹窗
- CSS 样式：Tailwind 工具类 + 自定义样式
- JavaScript：数据管理、事件处理、DOM 操作

---

## Task 1: 数据层实现 - 本地存储管理

**Files:**
- Modify: `time-period-attendance.html` (JavaScript 部分)

- [ ] **Step 1: 定义数据存储键和初始结构**

在 JavaScript 代码开头添加数据管理代码：

```javascript
// 数据存储键
const STORAGE_KEY = 'attendance_system_data'

// 模拟人员数据
const personnel = [
  { id: 1, name: '张三', department: '技术部' },
  { id: 2, name: '李四', department: '技术部' },
  { id: 3, name: '王五', department: '产品部' },
  { id: 4, name: '赵六', department: '产品部' },
  { id: 5, name: '孙七', department: '设计部' },
  { id: 6, name: '周八', department: '设计部' },
  { id: 7, name: '吴九', department: '运营部' },
  { id: 8, name: '郑十', department: '运营部' },
  { id: 9, name: '陈十一', department: '人事部' },
  { id: 10, name: '林十二', department: '财务部' },
]

// 时段 ID 计数器
let periodIdCounter = 1

// 获取初始数据结构
function getInitialData() {
  return {
    scheduleConfig: {
      "1": [], // 周一
      "2": [], // 周二
      "3": [], // 周三
      "4": [], // 周四
      "5": [], // 周五
      "6": [], // 周六
      "7": [], // 周日
    },
    attendanceRecords: {},
    meta: {
      lastUpdated: new Date().toISOString(),
      version: '1.0'
    }
  }
}
```

- [ ] **Step 2: 实现数据加载函数**

```javascript
// 从本地存储加载数据
function loadData() {
  try {
    const stored = localStorage.getItem(STORAGE_KEY)
    if (stored) {
      const data = JSON.parse(stored)
      // 更新 ID 计数器
      const allPeriods = Object.values(data.scheduleConfig).flat()
      if (allPeriods.length > 0) {
        const maxId = Math.max(...allPeriods.map(p => parseInt(p.id.split('_')[1])))
        periodIdCounter = maxId + 1
      }
      return data
    }
  } catch (error) {
    console.error('加载数据失败:', error)
  }
  return getInitialData()
}
```

- [ ] **Step 3: 实现数据保存函数**

```javascript
// 保存数据到本地存储
function saveData(data) {
  try {
    data.meta.lastUpdated = new Date().toISOString()
    localStorage.setItem(STORAGE_KEY, JSON.stringify(data))
    return true
  } catch (error) {
    console.error('保存数据失败:', error)
    return false
  }
}
```

- [ ] **Step 4: 实现日期格式化工具函数**

```javascript
// 格式化日期为 YYYY-MM-DD
function formatDate(date) {
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  return `${year}-${month}-${day}`
}

// 格式化时间
function formatTime(time) {
  return time || '--:--'
}

// 获取星期几（1-7，1=周一）
function getDayOfWeek(date) {
  const day = date.getDay()
  return day === 0 ? 7 : day
}

// 获取星期名称
function getDayName(dayOfWeek) {
  const names = ['', '周一', '周二', '周三', '周四', '周五', '周六', '周日']
  return names[dayOfWeek]
}
```

- [ ] **Step 5: 初始化全局数据变量**

```javascript
// 全局数据变量（在所有函数定义之后）
let appData = loadData()
let currentSelectedDay = getDayOfWeek(new Date())
```

- [ ] **Step 6: 提交数据层实现**

```bash
git add time-period-attendance.html
git commit -m "feat: 实现数据层 - 本地存储管理

- 定义数据结构（排班配置、打卡记录）
- 实现数据加载和保存函数
- 实现日期格式化工具
- 初始化全局状态

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Task 2: 左侧周导航组件

**Files:**
- Modify: `time-period-attendance.html` (HTML 结构和 JavaScript)

- [ ] **Step 1: 重构 HTML body 结构为双栏布局**

找到 `<body>` 标签，替换整个 body 内容为：

```html
<body class="min-h-screen bg-background">
  <div class="flex h-screen">
    <!-- 左侧导航栏 -->
    <aside class="w-60 bg-white shadow-lg flex flex-col">
      <!-- 系统标题 -->
      <div class="p-6 border-b border-gray-200">
        <h1 class="text-xl font-bold text-primary">时段打卡管理</h1>
        <p class="text-sm text-text/60 mt-1">7天循环排班系统</p>
      </div>

      <!-- 周导航 -->
      <nav id="weekNavigation" class="flex-1 p-4 space-y-2">
        <!-- 周一到周日按钮将在这里渲染 -->
      </nav>

      <!-- 底部操作区 -->
      <div class="p-4 border-t border-gray-200">
        <button
          id="scheduleManageBtn"
          class="w-full bg-primary text-white px-4 py-3 rounded-lg hover:bg-primary/90 transition-colors cursor-pointer font-medium flex items-center justify-center gap-2"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"></path>
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path>
          </svg>
          排班管理
        </button>
      </div>
    </aside>

    <!-- 右侧主内容区 -->
    <main class="flex-1 overflow-y-auto p-8">
      <!-- 日期标题 -->
      <div id="dateHeader" class="mb-6">
        <!-- 动态渲染 -->
      </div>

      <!-- 时段列表 -->
      <div id="periodsList" class="space-y-6">
        <!-- 时段卡片将在这里渲染 -->
      </div>

      <!-- 空状态 -->
      <div id="emptyState" class="hidden text-center py-20">
        <svg class="w-24 h-24 mx-auto mb-4 text-text/20" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
        </svg>
        <p class="text-text/40 text-lg">今天还没有配置时段</p>
        <p class="text-text/30 text-sm mt-2">点击"排班管理"按钮开始配置</p>
      </div>
    </main>
  </div>

  <!-- 排班管理弹窗（后续实现） -->
  <div id="scheduleModal" class="fixed inset-0 bg-black/50 hidden items-center justify-center z-50">
    <!-- 弹窗内容将在后续任务中实现 -->
  </div>

  <script>
    // JavaScript 代码
  </script>
</body>
```

- [ ] **Step 2: 实现周导航渲染函数**

在 `<script>` 标签内，全局变量初始化之后添加：

```javascript
// 渲染周导航
function renderWeekNavigation() {
  const nav = document.getElementById('weekNavigation')
  const today = new Date()
  const todayDayOfWeek = getDayOfWeek(today)

  // 计算本周的日期
  const weekDates = []
  const startOfWeek = new Date(today)
  startOfWeek.setDate(today.getDate() - todayDayOfWeek + 1)

  for (let i = 1; i <= 7; i++) {
    const date = new Date(startOfWeek)
    date.setDate(startOfWeek.getDate() + i - 1)
    weekDates.push({
      dayOfWeek: i,
      date: date,
      dayName: getDayName(i),
      dateNum: date.getDate()
    })
  }

  nav.innerHTML = weekDates.map(item => {
    const periods = appData.scheduleConfig[item.dayOfWeek]
    const hasPeriods = periods && periods.length > 0
    const isToday = item.dayOfWeek === todayDayOfWeek
    const isSelected = item.dayOfWeek === currentSelectedDay

    return `
      <button
        onclick="selectDay(${item.dayOfWeek})"
        class="w-full px-4 py-3 rounded-lg transition-all ${
          isSelected
            ? 'bg-primary text-white shadow-md'
            : 'hover:bg-primary/10 text-text'
        } cursor-pointer text-left relative"
      >
        <div class="flex justify-between items-center">
          <div>
            <div class="font-medium">${item.dayName}</div>
            <div class="text-sm ${isSelected ? 'text-white/80' : 'text-text/60'}">${item.dateNum}日</div>
          </div>
          ${hasPeriods ? `
            <span class="text-xs ${isSelected ? 'text-white/80' : 'text-text/60'}">
              ${periods.length}个时段
            </span>
          ` : ''}
        </div>
        ${isToday && !isSelected ? `
          <div class="absolute top-2 right-2 w-2 h-2 bg-cta rounded-full"></div>
        ` : ''}
      </button>
    `
  }).join('')
}
```

- [ ] **Step 3: 实现日期选择函数**

```javascript
// 选择日期
function selectDay(dayOfWeek) {
  currentSelectedDay = dayOfWeek
  renderWeekNavigation()
  renderDateHeader()
  renderPeriodsList()
}
```

- [ ] **Step 4: 实现日期标题渲染**

```javascript
// 渲染日期标题
function renderDateHeader() {
  const header = document.getElementById('dateHeader')
  const today = new Date()
  const todayDayOfWeek = getDayOfWeek(today)

  // 计算选中日期
  const startOfWeek = new Date(today)
  startOfWeek.setDate(today.getDate() - todayDayOfWeek + currentSelectedDay)

  const isToday = currentSelectedDay === todayDayOfWeek
  const dayName = getDayName(currentSelectedDay)
  const formattedDate = `${startOfWeek.getFullYear()}年${startOfWeek.getMonth() + 1}月${startOfWeek.getDate()}日`

  header.innerHTML = `
    <h2 class="text-3xl font-bold text-text">
      ${formattedDate} ${dayName}
      ${isToday ? '<span class="ml-2 text-lg text-cta font-medium">今天</span>' : ''}
    </h2>
  `
}
```

- [ ] **Step 5: 提交左侧导航组件**

```bash
git add time-period-attendance.html
git commit -m "feat: 实现左侧周导航组件

- 重构为双栏布局
- 实现周导航渲染（周一到周日）
- 实现日期选择功能
- 显示时段数量标记
- 当天高亮显示

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Task 3: 右侧主内容区 - 时段卡片

**Files:**
- Modify: `time-period-attendance.html` (JavaScript)

- [ ] **Step 1: 实现打卡统计计算函数**

```javascript
// 计算时段的打卡统计
function calculatePeriodStats(period) {
  const today = formatDate(new Date())
  const records = appData.attendanceRecords[today]?.[period.id] || []

  const total = period.personnel.length
  let checked = 0
  let absent = 0

  const details = period.personnel.map(personId => {
    const person = personnel.find(p => p.id === personId)
    const record = records.find(r => r.personId === personId)
    const checkInCount = record ? record.checkIns.length : 0

    if (checkInCount > 0) {
      checked++
    } else {
      absent++
    }

    return {
      ...person,
      checkInCount,
      hasCheckedIn: checkInCount > 0
    }
  })

  return { total, checked, absent, details }
}
```

- [ ] **Step 2: 实现时段卡片渲染函数**

```javascript
// 渲染单个时段卡片
function renderPeriodCard(period) {
  const stats = calculatePeriodStats(period)
  const checkedList = stats.details.filter(d => d.hasCheckedIn)
  const absentList = stats.details.filter(d => !d.hasCheckedIn)

  // 根据打卡次数计算颜色深度
  const getCheckInColor = (count) => {
    if (count === 0) return 'text-red-500'
    if (count === 1) return 'text-cta'
    if (count <= 3) return 'text-cta font-semibold'
    return 'text-cta font-bold'
  }

  return `
    <div class="bg-white rounded-2xl shadow-lg p-6 hover:shadow-xl transition-shadow duration-200">
      <!-- 卡片头部 -->
      <div class="flex justify-between items-start mb-4">
        <div>
          <h3 class="text-xl font-bold text-text mb-1">${period.name}</h3>
          <p class="font-mono text-sm text-text/70">${formatTime(period.startTime)} - ${formatTime(period.endTime)}</p>
        </div>
      </div>

      <!-- 统计栏 -->
      <div class="grid grid-cols-3 gap-3 mb-4">
        <div class="bg-background rounded-lg p-3 text-center">
          <div class="text-2xl font-bold font-mono text-text">${stats.total}</div>
          <div class="text-xs text-text/60">总人数</div>
        </div>
        <div class="bg-cta/10 rounded-lg p-3 text-center">
          <div class="text-2xl font-bold font-mono text-cta">${stats.checked}</div>
          <div class="text-xs text-text/60">已打卡</div>
        </div>
        <div class="bg-red-50 rounded-lg p-3 text-center">
          <div class="text-2xl font-bold font-mono text-red-500">${stats.absent}</div>
          <div class="text-xs text-text/60">未打卡</div>
        </div>
      </div>

      <!-- 人员列表 -->
      <div class="mb-4">
        <div class="text-sm font-medium text-text mb-2">人员列表</div>
        <div class="grid grid-cols-2 gap-2">
          ${stats.details.map(person => `
            <div class="flex items-center gap-2 px-3 py-2 rounded-lg ${
              person.hasCheckedIn ? 'bg-cta/10' : 'bg-red-50'
            }">
              <span class="${person.hasCheckedIn ? 'text-cta' : 'text-red-500'}">
                ${person.hasCheckedIn ? '✓' : '✗'}
              </span>
              <span class="flex-1 font-medium text-text">${person.name}</span>
              <span class="text-sm ${getCheckInColor(person.checkInCount)}">
                ${person.checkInCount > 0 ? `(${person.checkInCount}次)` : '(未打卡)'}
              </span>
            </div>
          `).join('')}
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="flex gap-2">
        <button
          onclick="simulateCheckIn('${period.id}')"
          class="flex-1 bg-cta text-white px-4 py-2 rounded-lg hover:bg-cta/90 transition-colors cursor-pointer text-sm font-medium"
        >
          模拟打卡
        </button>
        ${absentList.length > 0 ? `
          <button
            onclick="toggleAbsentList('${period.id}')"
            class="flex-1 border border-red-300 text-red-500 px-4 py-2 rounded-lg hover:bg-red-50 transition-colors cursor-pointer text-sm font-medium"
          >
            查看缺勤 (${absentList.length}人)
          </button>
        ` : ''}
      </div>

      <!-- 未打卡详情（默认隐藏） -->
      ${absentList.length > 0 ? `
        <div id="absent-${period.id}" class="hidden mt-4 p-3 bg-red-50 rounded-lg border border-red-200">
          <div class="text-sm font-medium text-red-600 mb-2">未打卡人员列表</div>
          <ul class="space-y-1">
            ${absentList.map(person => `
              <li class="flex items-center gap-2 text-sm text-text">
                <svg class="w-4 h-4 text-red-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
                <span class="font-medium">${person.name}</span>
                <span class="text-text/60">(${person.department})</span>
              </li>
            `).join('')}
          </ul>
        </div>
      ` : ''}
    </div>
  `
}
```

- [ ] **Step 3: 实现时段列表渲染函数**

```javascript
// 渲染时段列表
function renderPeriodsList() {
  const list = document.getElementById('periodsList')
  const emptyState = document.getElementById('emptyState')

  const periods = appData.scheduleConfig[currentSelectedDay] || []

  if (periods.length === 0) {
    list.innerHTML = ''
    emptyState.classList.remove('hidden')
  } else {
    emptyState.classList.add('hidden')
    list.innerHTML = periods.map(period => renderPeriodCard(period)).join('')
  }
}
```

- [ ] **Step 4: 实现展开/收起未打卡列表**

```javascript
// 切换未打卡列表显示
function toggleAbsentList(periodId) {
  const absentDiv = document.getElementById(`absent-${periodId}`)
  if (absentDiv) {
    absentDiv.classList.toggle('hidden')
  }
}
```

- [ ] **Step 5: 提交时段卡片组件**

```bash
git add time-period-attendance.html
git commit -m "feat: 实现时段卡片组件

- 实现打卡统计计算
- 渲染时段卡片（统计栏、人员列表）
- 显示打卡次数和状态
- 实现查看未打卡人员功能
- 根据打卡次数调整颜色深度

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Task 4: 排班管理弹窗

**Files:**
- Modify: `time-period-attendance.html` (HTML 和 JavaScript)

- [ ] **Step 1: 添加排班管理弹窗 HTML**

找到 `<div id="scheduleModal">` 标签，替换为完整的弹窗结构：

```html
<div id="scheduleModal" class="fixed inset-0 bg-black/50 hidden items-center justify-center z-50">
  <div class="bg-white rounded-2xl shadow-2xl max-w-3xl w-full mx-4 max-h-[90vh] overflow-hidden flex flex-col">
    <!-- 弹窗头部 -->
    <div class="p-6 border-b border-gray-200 flex justify-between items-center">
      <h2 class="text-2xl font-bold text-text">排班管理</h2>
      <button onclick="closeScheduleModal()" class="text-text/40 hover:text-text transition-colors cursor-pointer">
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
        </svg>
      </button>
    </div>

    <!-- 周选择器 -->
    <div class="p-4 border-b border-gray-200">
      <div id="weekTabs" class="flex gap-2">
        <!-- 周一到周日标签将在这里渲染 -->
      </div>
    </div>

    <!-- 时段列表区域 -->
    <div class="flex-1 overflow-y-auto p-6">
      <div id="schedulePeriodsList" class="space-y-3 mb-4">
        <!-- 时段项将在这里渲染 -->
      </div>

      <!-- 添加时段按钮 -->
      <button
        onclick="showAddPeriodForm()"
        class="w-full border-2 border-dashed border-gray-300 text-text/60 px-4 py-3 rounded-lg hover:border-primary hover:text-primary transition-colors cursor-pointer"
      >
        + 添加时段
      </button>
    </div>

    <!-- 底部操作区 -->
    <div class="p-6 border-t border-gray-200 flex gap-3">
      <button
        onclick="closeScheduleModal()"
        class="flex-1 px-6 py-3 border border-gray-300 text-text rounded-lg hover:bg-gray-50 transition-colors cursor-pointer"
      >
        取消
      </button>
      <button
        onclick="saveScheduleConfig()"
        class="flex-1 bg-primary text-white px-6 py-3 rounded-lg hover:bg-primary/90 transition-colors cursor-pointer font-medium"
      >
        保存配置
      </button>
    </div>
  </div>

  <!-- 添加/编辑时段表单（嵌套弹窗） -->
  <div id="periodFormModal" class="absolute inset-0 bg-black/30 hidden items-center justify-center">
    <div class="bg-white rounded-xl shadow-xl max-w-md w-full mx-4 max-h-[80vh] overflow-y-auto">
      <div class="p-6 space-y-4">
        <h3 class="text-xl font-bold text-text">添加时段</h3>

        <!-- 时段名称 -->
        <div>
          <label class="block text-sm font-medium text-text mb-2">
            时段名称 <span class="text-red-500">*</span>
          </label>
          <input
            type="text"
            id="periodName"
            placeholder="例如：早班、午班、晚班"
            class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent transition-all"
          >
        </div>

        <!-- 时间范围 -->
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-sm font-medium text-text mb-2">开始时间 <span class="text-red-500">*</span></label>
            <input
              type="time"
              id="periodStartTime"
              class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent transition-all"
            >
          </div>
          <div>
            <label class="block text-sm font-medium text-text mb-2">结束时间 <span class="text-red-500">*</span></label>
            <input
              type="time"
              id="periodEndTime"
              class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent transition-all"
            >
          </div>
        </div>

        <!-- 人员选择 -->
        <div>
          <label class="block text-sm font-medium text-text mb-2">选择人员 <span class="text-red-500">*</span></label>

          <!-- 搜索和筛选 -->
          <div class="mb-3 space-y-2">
            <input
              type="text"
              id="personnelSearch"
              placeholder="搜索人员姓名..."
              class="w-full px-3 py-2 border border-gray-300 rounded-lg text-sm"
              oninput="filterPersonnelList()"
            >
            <div class="flex gap-2 flex-wrap">
              <button onclick="filterByDepartment('')" class="px-3 py-1 text-xs rounded-full bg-primary text-white cursor-pointer">全部</button>
              <button onclick="filterByDepartment('技术部')" class="px-3 py-1 text-xs rounded-full bg-gray-200 text-text hover:bg-gray-300 cursor-pointer">技术部</button>
              <button onclick="filterByDepartment('产品部')" class="px-3 py-1 text-xs rounded-full bg-gray-200 text-text hover:bg-gray-300 cursor-pointer">产品部</button>
              <button onclick="filterByDepartment('设计部')" class="px-3 py-1 text-xs rounded-full bg-gray-200 text-text hover:bg-gray-300 cursor-pointer">设计部</button>
              <button onclick="filterByDepartment('运营部')" class="px-3 py-1 text-xs rounded-full bg-gray-200 text-text hover:bg-gray-300 cursor-pointer">运营部</button>
              <button onclick="filterByDepartment('人事部')" class="px-3 py-1 text-xs rounded-full bg-gray-200 text-text hover:bg-gray-300 cursor-pointer">人事部</button>
              <button onclick="filterByDepartment('财务部')" class="px-3 py-1 text-xs rounded-full bg-gray-200 text-text hover:bg-gray-300 cursor-pointer">财务部</button>
            </div>
          </div>

          <!-- 全选 -->
          <div class="mb-2">
            <label class="flex items-center gap-2 cursor-pointer">
              <input type="checkbox" id="selectAllPersonnel" onchange="toggleSelectAllPersonnel()" class="w-4 h-4 text-primary border-gray-300 rounded focus:ring-primary cursor-pointer">
              <span class="text-sm text-text">全选</span>
            </label>
          </div>

          <!-- 人员列表 -->
          <div class="border border-gray-300 rounded-lg p-3 max-h-48 overflow-y-auto">
            <div id="personnelCheckboxes" class="space-y-1">
              <!-- 人员复选框将在这里渲染 -->
            </div>
          </div>

          <p class="text-sm text-text/60 mt-2">已选择: <span id="selectedPersonnelCount" class="font-mono font-semibold">0</span> 人</p>
        </div>

        <!-- 表单按钮 -->
        <div class="flex gap-3 pt-2">
          <button
            onclick="closePeriodForm()"
            class="flex-1 px-4 py-2 border border-gray-300 text-text rounded-lg hover:bg-gray-50 transition-colors cursor-pointer"
          >
            取消
          </button>
          <button
            onclick="savePeriod()"
            class="flex-1 bg-primary text-white px-4 py-2 rounded-lg hover:bg-primary/90 transition-colors cursor-pointer font-medium"
          >
            确定
          </button>
        </div>
      </div>
    </div>
  </div>
</div>
```

- [ ] **Step 2: 实现弹窗状态管理变量**

在全局变量区域添加：

```javascript
// 排班管理弹窗状态
let scheduleModalSelectedDay = 1 // 弹窗中当前选中的星期
let editingPeriodId = null // 正在编辑的时段 ID
let currentFilter = {
  search: '',
  department: ''
}
```

- [ ] **Step 3: 实现周标签渲染**

```javascript
// 渲染周标签
function renderWeekTabs() {
  const tabs = document.getElementById('weekTabs')
  tabs.innerHTML = ''

  for (let i = 1; i <= 7; i++) {
    const periods = appData.scheduleConfig[i]
    const hasPeriods = periods && periods.length > 0
    const isSelected = i === scheduleModalSelectedDay

    const button = document.createElement('button')
    button.className = `px-4 py-2 rounded-lg transition-all relative ${
      isSelected
        ? 'bg-primary text-white'
        : 'bg-gray-100 text-text hover:bg-gray-200'
    } cursor-pointer`
    button.textContent = getDayName(i)
    button.onclick = () => selectScheduleDay(i)

    if (hasPeriods && !isSelected) {
      const dot = document.createElement('div')
      dot.className = 'absolute top-1 right-1 w-2 h-2 bg-cta rounded-full'
      button.appendChild(dot)
    }

    tabs.appendChild(button)
  }
}
```

- [ ] **Step 4: 实现排班时段列表渲染**

```javascript
// 渲染排班时段列表
function renderSchedulePeriodsList() {
  const list = document.getElementById('schedulePeriodsList')
  const periods = appData.scheduleConfig[scheduleModalSelectedDay] || []

  if (periods.length === 0) {
    list.innerHTML = '<p class="text-center text-text/40 py-8">还没有配置时段</p>'
    return
  }

  list.innerHTML = periods.map(period => `
    <div class="flex items-center justify-between p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors">
      <div class="flex-1">
        <div class="font-medium text-text">${period.name}</div>
        <div class="text-sm text-text/60 font-mono">${formatTime(period.startTime)} - ${formatTime(period.endTime)}</div>
        <div class="text-xs text-text/50 mt-1">${period.personnel.length} 人</div>
      </div>
      <div class="flex gap-2">
        <button
          onclick="editPeriod('${period.id}')"
          class="text-primary hover:bg-primary/10 px-3 py-1 rounded transition-colors cursor-pointer text-sm"
        >
          编辑
        </button>
        <button
          onclick="deletePeriod('${period.id}')"
          class="text-red-500 hover:bg-red-50 px-3 py-1 rounded transition-colors cursor-pointer text-sm"
        >
          删除
        </button>
      </div>
    </div>
  `).join('')
}
```

- [ ] **Step 5: 实现时段表单人员列表渲染**

```javascript
// 渲染人员复选框列表
function renderPersonnelCheckboxes() {
  const container = document.getElementById('personnelCheckboxes')
  const searchTerm = currentFilter.search.toLowerCase()
  const departmentFilter = currentFilter.department

  // 获取已选择的人员 ID
  let selectedIds = []
  if (editingPeriodId) {
    const period = appData.scheduleConfig[scheduleModalSelectedDay].find(p => p.id === editingPeriodId)
    if (period) {
      selectedIds = period.personnel
    }
  }

  const filtered = personnel.filter(p => {
    const matchesSearch = p.name.toLowerCase().includes(searchTerm)
    const matchesDepartment = !departmentFilter || p.department === departmentFilter
    return matchesSearch && matchesDepartment
  })

  container.innerHTML = filtered.map(p => `
    <label class="flex items-center gap-2 p-2 hover:bg-gray-50 rounded cursor-pointer transition-colors">
      <input
        type="checkbox"
        value="${p.id}"
        class="personnel-checkbox w-4 h-4 text-primary border-gray-300 rounded focus:ring-primary cursor-pointer"
        ${selectedIds.includes(p.id) ? 'checked' : ''}
        onchange="updateSelectedCount()"
      >
      <div class="flex-1">
        <span class="text-sm text-text">${p.name}</span>
        <span class="text-xs text-text/60 ml-1">(${p.department})</span>
      </div>
    </label>
  `).join('')

  updateSelectedCount()
  updateSelectAllCheckbox()
}
```

- [ ] **Step 6: 实现筛选和选择功能**

```javascript
// 筛选人员列表
function filterPersonnelList() {
  currentFilter.search = document.getElementById('personnelSearch').value
  renderPersonnelCheckboxes()
}

// 按部门筛选
function filterByDepartment(department) {
  currentFilter.department = department

  // 更新部门按钮样式
  const buttons = document.querySelectorAll('#periodFormModal .flex.gap-2 button')
  buttons.forEach(btn => {
    if (btn.textContent === department || (department === '' && btn.textContent === '全部')) {
      btn.className = 'px-3 py-1 text-xs rounded-full bg-primary text-white cursor-pointer'
    } else {
      btn.className = 'px-3 py-1 text-xs rounded-full bg-gray-200 text-text hover:bg-gray-300 cursor-pointer'
    }
  })

  renderPersonnelCheckboxes()
}

// 更新已选择人数
function updateSelectedCount() {
  const checked = document.querySelectorAll('.personnel-checkbox:checked')
  document.getElementById('selectedPersonnelCount').textContent = checked.length
  updateSelectAllCheckbox()
}

// 全选/取消全选
function toggleSelectAllPersonnel() {
  const selectAll = document.getElementById('selectAllPersonnel')
  const checkboxes = document.querySelectorAll('.personnel-checkbox')
  checkboxes.forEach(cb => cb.checked = selectAll.checked)
  updateSelectedCount()
}

// 更新全选复选框状态
function updateSelectAllCheckbox() {
  const checkboxes = document.querySelectorAll('.personnel-checkbox')
  const checked = document.querySelectorAll('.personnel-checkbox:checked')
  const selectAll = document.getElementById('selectAllPersonnel')

  if (checkboxes.length === 0) {
    selectAll.checked = false
    selectAll.indeterminate = false
  } else if (checked.length === checkboxes.length) {
    selectAll.checked = true
    selectAll.indeterminate = false
  } else if (checked.length > 0) {
    selectAll.checked = false
    selectAll.indeterminate = true
  } else {
    selectAll.checked = false
    selectAll.indeterminate = false
  }
}
```

- [ ] **Step 7: 实现打开/关闭弹窗功能**

```javascript
// 打开排班管理弹窗
function openScheduleModal() {
  scheduleModalSelectedDay = currentSelectedDay
  renderWeekTabs()
  renderSchedulePeriodsList()
  document.getElementById('scheduleModal').classList.remove('hidden')
  document.getElementById('scheduleModal').classList.add('flex')
}

// 关闭排班管理弹窗
function closeScheduleModal() {
  document.getElementById('scheduleModal').classList.add('hidden')
  document.getElementById('scheduleModal').classList.remove('flex')
  editingPeriodId = null
}

// 选择排班日
function selectScheduleDay(dayOfWeek) {
  scheduleModalSelectedDay = dayOfWeek
  renderWeekTabs()
  renderSchedulePeriodsList()
}
```

- [ ] **Step 8: 实现时段表单功能**

```javascript
// 显示添加时段表单
function showAddPeriodForm() {
  editingPeriodId = null
  document.getElementById('periodName').value = ''
  document.getElementById('periodStartTime').value = ''
  document.getElementById('periodEndTime').value = ''
  document.getElementById('personnelSearch').value = ''
  currentFilter = { search: '', department: '' }

  renderPersonnelCheckboxes()

  document.getElementById('periodFormModal').classList.remove('hidden')
  document.getElementById('periodFormModal').classList.add('flex')
}

// 编辑时段
function editPeriod(periodId) {
  editingPeriodId = periodId
  const period = appData.scheduleConfig[scheduleModalSelectedDay].find(p => p.id === periodId)

  if (!period) return

  document.getElementById('periodName').value = period.name
  document.getElementById('periodStartTime').value = period.startTime
  document.getElementById('periodEndTime').value = period.endTime
  document.getElementById('personnelSearch').value = ''
  currentFilter = { search: '', department: '' }

  renderPersonnelCheckboxes()

  document.getElementById('periodFormModal').classList.remove('hidden')
  document.getElementById('periodFormModal').classList.add('flex')
}

// 关闭时段表单
function closePeriodForm() {
  document.getElementById('periodFormModal').classList.add('hidden')
  document.getElementById('periodFormModal').classList.remove('flex')
  editingPeriodId = null
}

// 保存时段
function savePeriod() {
  const name = document.getElementById('periodName').value.trim()
  const startTime = document.getElementById('periodStartTime').value
  const endTime = document.getElementById('periodEndTime').value

  const checkedBoxes = document.querySelectorAll('.personnel-checkbox:checked')
  const personnelIds = Array.from(checkedBoxes).map(cb => parseInt(cb.value))

  if (!name) {
    alert('请输入时段名称')
    return
  }

  if (!startTime || !endTime) {
    alert('请选择时间范围')
    return
  }

  if (personnelIds.length === 0) {
    alert('请至少选择一名人员')
    return
  }

  if (editingPeriodId) {
    // 编辑现有时段
    const period = appData.scheduleConfig[scheduleModalSelectedDay].find(p => p.id === editingPeriodId)
    if (period) {
      period.name = name
      period.startTime = startTime
      period.endTime = endTime
      period.personnel = personnelIds
    }
  } else {
    // 添加新时段
    const newPeriod = {
      id: `period_${periodIdCounter++}`,
      name,
      startTime,
      endTime,
      personnel: personnelIds
    }
    appData.scheduleConfig[scheduleModalSelectedDay].push(newPeriod)
  }

  closePeriodForm()
  renderSchedulePeriodsList()
}

// 删除时段
function deletePeriod(periodId) {
  if (!confirm('确定要删除这个时段吗？')) return

  appData.scheduleConfig[scheduleModalSelectedDay] =
    appData.scheduleConfig[scheduleModalSelectedDay].filter(p => p.id !== periodId)

  renderSchedulePeriodsList()
}
```

- [ ] **Step 9: 实现保存配置**

```javascript
// 保存排班配置
function saveScheduleConfig() {
  if (saveData(appData)) {
    alert('配置保存成功！')
    closeScheduleModal()
    renderWeekNavigation()
    renderPeriodsList()
  } else {
    alert('保存失败，请重试')
  }
}
```

- [ ] **Step 10: 绑定排班管理按钮事件**

在页面初始化代码中添加事件监听：

```javascript
// 绑定排班管理按钮
document.getElementById('scheduleManageBtn').addEventListener('click', openScheduleModal)
```

- [ ] **Step 11: 提交排班管理弹窗**

```bash
git add time-period-attendance.html
git commit -m "feat: 实现排班管理弹窗

- 实现周标签切换
- 实现时段列表管理（添加/编辑/删除）
- 实现人员选择（搜索、部门筛选、全选）
- 实现表单验证
- 实现配置保存功能

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Task 5: 模拟打卡功能

**Files:**
- Modify: `time-period-attendance.html` (JavaScript)

- [ ] **Step 1: 实现随机时间生成函数**

```javascript
// 生成时段内的随机时间
function generateRandomTime(startTime, endTime) {
  const [startHour, startMin] = startTime.split(':').map(Number)
  const [endHour, endMin] = endTime.split(':').map(Number)

  const startMinutes = startHour * 60 + startMin
  const endMinutes = endHour * 60 + endMin

  const randomMinutes = startMinutes + Math.floor(Math.random() * (endMinutes - startMinutes))

  const hour = Math.floor(randomMinutes / 60)
  const minute = randomMinutes % 60

  return `${String(hour).padStart(2, '0')}:${String(minute).padStart(2, '0')}`
}
```

- [ ] **Step 2: 实现模拟打卡函数**

```javascript
// 模拟打卡
function simulateCheckIn(periodId) {
  const dayOfWeek = currentSelectedDay
  const period = appData.scheduleConfig[dayOfWeek].find(p => p.id === periodId)

  if (!period) {
    alert('时段不存在')
    return
  }

  const today = formatDate(new Date())

  // 初始化今天的打卡记录
  if (!appData.attendanceRecords[today]) {
    appData.attendanceRecords[today] = {}
  }

  // 生成模拟打卡数据
  const records = period.personnel.map(personId => {
    // 70-100% 的人会打卡
    const willCheckIn = Math.random() > 0.3

    if (willCheckIn) {
      // 生成 1-5 次随机打卡时间
      const checkInCount = Math.floor(Math.random() * 5) + 1
      const checkIns = []

      for (let i = 0; i < checkInCount; i++) {
        checkIns.push(generateRandomTime(period.startTime, period.endTime))
      }

      // 按时间排序
      checkIns.sort()

      return { personId, checkIns }
    } else {
      return { personId, checkIns: [] }
    }
  })

  appData.attendanceRecords[today][periodId] = records
  saveData(appData)

  // 重新渲染
  renderPeriodsList()

  alert('打卡数据已生成！')
}
```

- [ ] **Step 3: 提交模拟打卡功能**

```bash
git add time-period-attendance.html
git commit -m "feat: 实现模拟打卡功能

- 实现随机时间生成
- 生成 70-100% 打卡率
- 每人生成 1-5 次打卡记录
- 保存打卡数据到本地存储
- 实时更新界面显示

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Task 6: 初始化与日期处理

**Files:**
- Modify: `time-period-attendance.html` (JavaScript)

- [ ] **Step 1: 实现页面初始化函数**

```javascript
// 页面初始化
function initApp() {
  const today = new Date()
  currentSelectedDay = getDayOfWeek(today)

  // 渲染界面
  renderWeekNavigation()
  renderDateHeader()
  renderPeriodsList()
}
```

- [ ] **Step 2: 在 script 标签末尾调用初始化**

```javascript
// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', initApp)
```

- [ ] **Step 3: 提交初始化功能**

```bash
git add time-period-attendance.html
git commit -m "feat: 实现页面初始化

- 自动选中今天的星期
- 渲染所有界面组件
- 页面加载完成后初始化

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Task 7: 测试与验证

**Files:**
- Test: 在浏览器中打开 `time-period-attendance.html`

- [ ] **Step 1: 测试周导航功能**

在浏览器中打开文件，验证：
- 左侧显示周一到周日的导航
- 今天的日期自动高亮并选中
- 点击不同日期可以切换
- 显示时段数量标记

- [ ] **Step 2: 测试排班管理功能**

点击"排班管理"按钮，验证：
- 弹窗正确打开
- 周标签切换正常
- 可以添加新时段
- 可以编辑时段
- 可以删除时段
- 人员选择和筛选正常
- 保存配置成功

- [ ] **Step 3: 测试打卡统计功能**

为某天添加时段后，验证：
- 右侧显示时段卡片
- 统计数据正确（总人数、已打卡、未打卡）
- 人员列表显示正常
- 打卡次数正确显示

- [ ] **Step 4: 测试模拟打卡功能**

点击"模拟打卡"按钮，验证：
- 生成打卡数据
- 统计数据更新
- 人员打卡状态变化
- 打卡次数显示正确
- 数据保存到本地存储（刷新页面后仍存在）

- [ ] **Step 5: 测试日期切换**

验证：
- 刷新页面后自动选中今天
- 切换到其他日期，显示对应的时段配置
- 不同日期的打卡记录独立

- [ ] **Step 6: 最终提交**

```bash
git add time-period-attendance.html
git commit -m "test: 完成7天循环时段打卡系统测试

验证功能：
- 周导航功能正常
- 排班管理功能完整
- 打卡统计准确
- 模拟打卡正常
- 日期切换正确
- 数据持久化成功

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## 成功标准验证

完成所有任务后，系统应该满足：

- ✅ 用户可以为一周的每一天独立配置时段
- ✅ 系统根据当天星期自动显示对应的排班
- ✅ 打卡统计准确显示总人数、已打卡、未打卡
- ✅ 显示人员在时段内的打卡次数
- ✅ 数据保存到本地存储，刷新不丢失
- ✅ 界面简洁清晰，操作流畅

---

## 注意事项

1. **浏览器兼容性**：代码使用了现代 JavaScript 特性，需要支持 ES6+ 的浏览器
2. **本地存储限制**：LocalStorage 通常有 5-10MB 限制，足够存储大量打卡记录
3. **数据安全**：数据保存在浏览器本地，清除浏览器数据会丢失记录
4. **时区处理**：日期处理使用本地时区，不同设备可能显示不同日期

---

## 后续优化建议

- [ ] 添加导出功能（CSV/Excel）
- [ ] 实现数据备份与恢复
- [ ] 添加打印功能
- [ ] 优化移动端体验
- [ ] 添加打卡时间段验证（不能过早或过晚）
- [ ] 实现批量导入人员数据
