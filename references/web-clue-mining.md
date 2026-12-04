# 全网多维线索与盘中实时盘面抓取引擎 (v3.8)

## 0. 废除"散户热榜"铁律
**彻底弃用东方财富人气榜、同花顺个股热榜作为选股依据!**

## 1. 实战派龙头选手言论自动化抓取三层流水线 (早晚盘必做)
1. **第一层(YouTube 语音字幕)**: 用 `youtube_mcp:search` + `youtube_mcp:get_video_transcript` 直抓 **全能的野人哥**、**大胡子直播间(野人哥/摇头哥/阿笑哥/863哥)**、**AnthonyGao**、**90秒公司档案**、**金蛋A股联动复盘**。
2. **第二层(全网精准切片深读)**: `google:search` + `google:browse` 深读财联社涨停梯队、龙虎榜与晚间公告。
3. **第三层(云端浏览器兜底)**: `web_browser_agent:actuate` 直查国内原站主页或实时行情页。

## 2. 实时抓取盘面与盘中消息协议 (`09:25` 竞价及 `09:30-15:00` 盘中必做, v3.8)
- **级1(`google:browse`)**: 并行直读 `https://www.cls.cn/telegraph`、`https://finance.sina.cn/stock/dpps`、`https://stock.eastmoney.com/a/cdpfx.html` 及个股页 `https://quote.eastmoney.com/{sh|sz}{CODE}.html`、`https://q.stock.sohu.com/cn/{CODE}/index.shtml`。
- **级2(`web_browser_agent:actuate`)**: 静态页无法加载 JS 动态分时/五档/封单/实时成交额时, 先查 `system:web-browsing-v2` 再用云端浏览器直抓实时盘口, 必须核对报价时间戳(`HH:MM`)。
