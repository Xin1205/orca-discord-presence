import json,sys
p=sys.argv[1]; m=json.load(open(p,encoding='utf-8'))
m['version']='1.2.2'
m['description']='把歐卡的工作狀態顯示在 Discord 個人檔案上（正在玩）。每個欄位都要自己打開才會顯示。與 Discord 官方無關。繁中版。'
cmd={'presence.toggle':'Discord 狀態：開／關','presence.open-panel':'Discord 狀態：顯示或隱藏面板','presence.status':'Discord 狀態：查看目前狀態','presence.reload':'Discord 狀態：重新連線','presence.detail-level':'Discord 狀態：切換顯示詳細度','presence.toggle-branch':'Discord 狀態：顯示分支 開／關','presence.toggle-agent-state':'Discord 狀態：顯示 AI 房狀態 開／關','presence.toggle-terminals':'Discord 狀態：顯示終端機數 開／關','presence.toggle-machine':'Discord 狀態：顯示電腦名稱 開／關','presence.toggle-elapsed':'Discord 狀態：顯示計時 開／關','presence.toggle-bridge':'Discord 狀態：遠端橋接 開／關','presence.debug-logging':'Discord 狀態：除錯記錄 開／關','presence.toggle-open-button':'Discord 狀態：顯示按鈕 開／關','presence.toggle-agent-count':'Discord 狀態：顯示 AI 房數 開／關','presence.clear':'Discord 狀態：清除','presence.configure':'Discord 狀態：設定'}
c=m['contributes']
for x in c['commands']: x['title']=cmd[x['id']]
c['panels'][0]['title']='Discord 狀態'
c['statusBarItems'][0]['tooltip']='Discord 狀態顯示'
S={
'enabled':('顯示 Discord 狀態','總開關。關掉會清除妳在 Discord 上的狀態。'),
'detailLevel':('顯示詳細度','Discord 能看到多少歐卡資訊。「一般」不顯示專案、分支與電腦名稱。',['關閉','一般（只顯示一句話）','工作區','完整']),
'applicationId':('Discord 應用程式編號','你自己的 Discord 應用程式編號。維持原值就用作者提供的；填錯會自動退回原值。'),
'machineLabel':('電腦名稱','取代本機名稱顯示的名字。只在「顯示電腦名稱」開啟且詳細度不是「一般」時使用；空白就用本機名稱。'),
'showBranch':('顯示 Git 分支','顯示分支名稱。詳細度要是「完整」。'),
'showAgentState':('顯示 AI 房狀態','顯示 AI 正在工作、等待或卡住。'),
'showTerminals':('顯示終端機數','顯示開了幾個終端機。'),
'showMachine':('顯示電腦名稱','顯示電腦名稱。詳細度要是「完整」。'),
'showElapsed':('顯示計時','在 Discord 上顯示經過時間。'),
'elapsedMode':('計時方式','「本次工作時間」在歐卡有動作時累計，閒置 30 分鐘歸零。',['本次在歐卡的工作時間','目前 AI 狀態持續的時間']),
'showStatusBar':('顯示底部狀態列','在歐卡底部狀態列顯示一顆按鈕。'),
'bridgeEnabled':('使用遠端橋接','本機連不到 Discord 時（例如在遠端電腦），改送到橋接小程式。預設關閉。'),
'bridgeUrl':('橋接網址','負責連 Discord 的橋接小程式網址（http 或 https）。不用就留空。'),
'debugLogging':('除錯記錄','把詳細的診斷資訊寫進外掛記錄檔。繁中版預設關閉。'),
'openUrl':('按鈕網址','Discord 上選用按鈕的 HTTPS 連結。留空就沒有按鈕。'),
'showOpenButton':('顯示按鈕','在 Discord 狀態加一顆按鈕。要先填按鈕網址。'),
'openButtonLabel':('按鈕文字','Discord 按鈕上的字（1～32 字）。'),
'showAgentCount':('顯示 AI 房數','顯示有幾個 AI 在跑。'),
'showProject':('顯示專案名稱','在工作區名稱前加專案名稱。詳細度要是「工作區」或「完整」。'),
'showSessionStats':('顯示對話統計','把本機 AI 的 token 數或訊息數顯示在 Discord 上。預設關閉，開啟才會讀對話歷史。',['關閉','Token 數','訊息數','兩者都顯示']),
'showLeaderboards':('顯示排行榜卡片','在面板顯示本機各工作區的訊息與 token 排行。只在面板，不會送到 Discord。'),
'hiddenPanels':('隱藏的區塊','要隱藏的面板區塊，用逗號分隔（英文代號照原樣）：preview, strip, tiles, sink, client, detail, agents, toggles, actions, leaderboards, logs。面板上的眼睛按鈕會改這裡。'),
'panelOrder':('區塊順序','面板區塊的自訂順序，用逗號分隔（英文代號照原樣）。留空用預設順序。'),
}
for s in c['settings']:
    t=S[s['key']]; s['title'],s['description']=t[0],t[1]
    if len(t)>2: s['enumLabels']=t[2]
    if s['key']=='debugLogging': s['default']=False
json.dump(m,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2); open(p,'a',encoding='utf-8').write('\n')
print('ok')
