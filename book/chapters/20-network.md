# 第 20 章　网络与 VPN

网络问题有个麻烦的地方：用户看到的只是结果，"连不上""很慢""盘不见了"。原因却可能出在好几个地方：电脑本身、家里或酒店的网络、VPN、公司的服务器。光听用户描述，很难判断是哪一层出了问题。

所以这类问题特别适合用排除法（第 13 章）：一次只换一个条件。普通网站能不能打开？换个网络行不行？同事能不能访问？公司允许断开 VPN 时，再用获准在 VPN 外访问的页面比较。每个回答都能帮你决定先查哪一段连接。

## VPN 连不上

### 按这个顺序问

- 🔊 What happens when you click Connect?（S：点"连接"以后是什么情况）
- 🔊 Does it give you an error, or does it just keep spinning?（E：是报错，还是一直转圈）
- 🔊 What does the error say, exactly?（E：报错原文）
- 🔊 Can you get to regular websites, like google.com?（排除法：先看普通网络通不通）
- 🔊 Are you at home, or somewhere else, like a hotel or a coffee shop?（P：在哪儿上网）
- 🔊 When did it last work for you?（O：上次能用是什么时候）
- 🔊 Has anything changed since then, like a new router or a laptop update?（C：有什么变化）
- 🔊 Have you tried restarting the laptop?（T：试过重启吗）
- 🔊 Does it connect if you switch to your phone's hotspot?（排除法：换个网络试试）
- 🔊 Is there anything you need the VPN for right now?（I：现在急着用什么）

### 示范对话

#### 对话：在酒店连不上 VPN（电话）

> **Agent:** IT Service Desk, this is Alex. How can I help?
> **User (Lauren):** Hey, my VPN won't connect. I'm working from a hotel this week.
> **Agent:** Okay, let's take a look. What happens when you click Connect?
> **User (Lauren):** It thinks about it for a while, and then it says "Connection failed."
> **Agent:** Got it. Can you get to regular websites, like google.com?
> **User (Lauren):** Um, actually, no. Nothing loads.
> **Agent:** Okay, that's helpful. When you joined the hotel Wi-Fi, did a page pop up asking you to log in or accept some terms?
> **User (Lauren):** I don't think so. Should it have?
> **Agent:** Can you check the Wi-Fi name and sign-in steps with the front desk? Once you've joined the hotel's official network, open its sign-in page the way the front desk showed you.
> **User (Lauren):** Okay, I checked with them. It wants my room number and last name, just like they said.
> **Agent:** Go ahead and follow the hotel's instructions on that page. Keep your work password and verification codes private. Can you reach other sites now?
> **User (Lauren):** Yep, Google works.
> **Agent:** Great. Now try the VPN again. What happens?
> **User (Lauren):** It says connected!
> **Agent:** Great. The VPN connected after you signed in to the hotel's Wi-Fi. If it happens again, check with the front desk about Wi-Fi access first. Anything else I can help with?
> **User (Lauren):** Nope, that's it. Thanks, Alex.

点评：

- "Can you get to regular websites…?" 是这个场景里最重要的一问。普通网站也打不开，可以先查网络连接和酒店的上网步骤。
- 酒店、机场、咖啡馆的 Wi-Fi，常常要先在一个网页上登录或点同意。这个页面没打开之前，VPN 当然连不上。
- "did a page pop up asking you to log in…?" 问的是用户看到了什么。酒店的网络名和登录步骤请前台确认，工作账号、密码和验证码留在公司认可的登录页面。
- 最后一句告诉用户下次先检查什么，可能就省了一通电话。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问点"连接"以后的情况 | What happens? | What happens when you click Connect? | Could you tell me what you see after you click Connect? |
| 问普通网站能不能打开 | Can you browse? | Can you get to regular websites, like google.com? | Are you able to open regular websites at the moment? |
| 问上次能用是什么时候 | When did it work? | When did it last work for you? | Do you remember when the VPN last connected for you? |
| 问换成手机热点行不行 | Hotspot? | Does it connect if you switch to your phone's hotspot? | Would you be able to try connecting through your phone's hotspot? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "It just keeps spinning." | 一直在转圈 | How long does it spin before it gives up? |
| "It connects, then drops." | 连上了又断开 | How long does it stay connected before it drops? |
| "I'm working from a hotel this week." | 这周在酒店办公 | Did a hotel sign-in page pop up when you joined the Wi-Fi? |
| "The internet's fine. It's just the VPN." | 网是好的，就是 VPN 不行 | Okay. What does the VPN say when it fails? |

### 换成 Teams 或邮件

VPN 连不上的时候，Teams 和 Outlook 一般还能用，所以用户常常直接在 Teams 里找你：

> Alex: Hi Lauren, I saw your message about the VPN. Quick question: can you open regular websites right now?
>
> Alex: Thanks. When the VPN fails, does it show an error, or does it just keep spinning?
>
> Alex: Could you send me a screenshot of the error?
>
> Alex: Got it. Are you on your home Wi-Fi, or somewhere else, like a hotel?

## 办公室 Wi-Fi 老是断

### 按这个顺序问

- 🔊 Is it dropping completely, or just getting really slow?（S：是断开，还是变慢）
- 🔊 How often does it drop, roughly?（O：大概多久断一次）
- 🔊 When did it start?（O：什么时候开始的）
- 🔊 Where in the building are you sitting?（P：坐在哪儿）
- 🔊 Does it happen everywhere in the building, or just at your desk?（排除法：换个地方行不行）
- 🔊 Do the people around you have the same problem?（P：周围的同事也这样吗）
- 🔊 Has anything changed, like moving desks or a laptop update?（C：有什么变化）
- 🔊 Can I take a look at your Wi-Fi settings?（许可）
- 🔊 Which network does it say you're connected to?（让用户描述他看到的）
- 🔊 Have you tried forgetting the network and joining it again?（T：试过什么）
- 🔊 Does it stay connected if you plug into the dock?（排除法：换成有线）

### 示范对话

#### 对话：换了座位以后 Wi-Fi 老断（柜台）

> **User (Dave):** Hey, my Wi-Fi keeps cutting out at my desk. It's been like this all week.
> **Agent:** That sounds annoying. Is it dropping completely, or just getting really slow?
> **User (Dave):** Completely. The icon gets a little globe on it, and then it comes back a minute later.
> **Agent:** Got it. Where in the building are you sitting?
> **User (Dave):** Third floor, by the windows on the east side. I just moved there on Monday.
> **Agent:** Oh, so it started around when you moved?
> **User (Dave):** Yeah, actually. Now that you say it.
> **Agent:** Okay. Do the people around you have the same problem?
> **User (Dave):** Not sure. Nobody's said anything.
> **Agent:** Can I take a look at your Wi-Fi settings?
> **User (Dave):** Sure, go ahead.
> **Agent:** Thanks. Okay, it looks like your laptop picked up Brightline-Guest instead of Brightline-Corp. That happens sometimes when the main signal is weak.
> **User (Dave):** Huh. I might've clicked on the guest one once when the other one wasn't working.
> **Agent:** No worries. The guest network is slower and less stable, so that could explain the drops. I'll switch you back to Corp and remove the guest one. Can you try it at your desk for an hour and let me know?
> **User (Dave):** Sure, will do.
> **Agent:** Great. And since you just moved, I'll ask our network team to check the signal on that side of the floor.

点评：

- 第一句就是二选一："dropping completely, or just getting really slow?"。断开和变慢，查的方向不一样。
- "Where in the building are you sitting?" 本来是问地点，结果引出了"周一换了座位"这个关键的变化。用户自己往往想不到要提这种事，要靠你问出来。
- 原因说成 "your laptop picked up Brightline-Guest… That happens sometimes"，没有说"你连错网了"。这样用户也愿意说出 "I might've clicked on the guest one"。
- 最后 Alex 主动提出请网络组查一下那片区域的信号。怎么向同事和二线提问，见第 18 章。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是断开还是变慢 | Drop or slow? | Is it dropping completely, or just getting really slow? | Could you tell me whether it disconnects completely, or just slows down? |
| 问坐在哪儿 | Where are you? | Where in the building are you sitting? | Which floor and area are you working from? |
| 问周围同事有没有同样问题 | Others too? | Do the people around you have the same problem? | Do you know if anyone sitting near you is having the same issue? |
| 请他让你看一下设置 | Let me see? | Can I take a look at your Wi-Fi settings? | Do you mind if I take a quick look at your Wi-Fi settings? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "The Wi-Fi's flaky." | Wi-Fi 时好时坏 | How often does it drop, roughly? |
| "It says connected, no internet." | 显示已连接，但上不了网 | Which network does it say you're connected to? |
| "There's a little globe on the icon." | 图标上有个小地球 | That means no internet. Does it come back on its own? |
| "It's fine in the meeting rooms." | 在会议室里是好的 | Good to know. So it's mainly at your desk, right? |

### 换成 Teams 或邮件

如果要先收集信息，再安排人去现场看，可以发一封这样的邮件：

> Hi Dave,
>
> Sorry to hear the Wi-Fi keeps dropping. To help us narrow it down, could you let me know:
>
> 1. Where you sit (floor and area)
> 2. Roughly how often it drops
> 3. Which network the laptop shows when it's connected (Brightline-Corp or Brightline-Guest)
> 4. Whether it also happens in other parts of the building
>
> Thanks,
>
> Alex

## 网络盘不见了

### 按这个顺序问

- 🔊 Which drive is it? Do you remember the letter?（S：哪个盘）
- 🔊 When you open File Explorer and click "This PC," what do you see?（让用户描述他看到的）
- 🔊 Is it missing completely, or is there a red X on it?（S：是没了，还是有红叉）
- 🔊 Are you in the office today, or working from home?（P：在哪儿）
- 🔊 Are you connected to the VPN right now?（P：连着 VPN 吗）
- 🔊 When did you last see it?（O：上次看到是什么时候）
- 🔊 Did your laptop restart or install updates recently?（C：有什么变化）
- 🔊 Can your teammates still get to it?（P：同事能访问吗）
- 🔊 Can you try typing the full path into the address bar?（排除法：直接输入路径）
- 🔊 Is there something you need from it right now?（I：急着用什么）

### 示范对话

#### 对话：S 盘不见了（Teams 语音）

> **User (Emily):** Hi Alex, my S drive is gone. I need to grab a contract off it.
> **Agent:** Okay, let's find it. When you open File Explorer and click "This PC," what do you see?
> **User (Emily):** I see my C drive, and that's it.
> **Agent:** Got it. Are you in the office today, or working from home?
> **User (Emily):** Home.
> **Agent:** And are you connected to the VPN right now?
> **User (Emily):** I thought so. Let me check… oh. It says disconnected.
> **Agent:** The S drive needs the company network. Can you connect to the VPN and check again?
> **User (Emily):** Okay, connected… it's still not there.
> **Agent:** Hmm, okay. Can you try typing the path into the address bar at the top? It's backslash, backslash, fs01, backslash, shared.
> **User (Emily):** Okay… yep, I can see the folders now.
> **Agent:** Great, you can reach the folders by path. Let's check the drive mapping so it shows up as S again. Is that okay?
> **User (Emily):** Yes, please.
> **Agent:** Is it okay if I connect remotely? It'll only take a minute.

点评：

- "When you open File Explorer… what do you see?" 让用户描述他看到的。如果问 "Is your drive mapped?"，用户多半不知道 mapped 是什么意思。
- 先问地点和 VPN。在家办公时，公司的网络盘要连上 VPN 才看得到，这是最常见的原因。
- 连上 VPN 后，直接输入路径能访问这个文件夹，就可以先查 S 盘的映射。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问"此电脑"下面看到什么 | What do you see? | When you open File Explorer, what do you see under "This PC"? | Could you open File Explorer and tell me which drives you see under "This PC"? |
| 问是完全没了还是有红叉 | Gone or red X? | Is it missing completely, or is there a red X on it? | Is the drive missing entirely, or does it show a red X? |
| 问是否连着 VPN | VPN on? | Are you connected to the VPN right now? | Could you check whether the VPN is connected at the moment? |
| 问同事能不能访问 | Others okay? | Can your teammates still get to it? | Do you know if your teammates can still access the drive? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "My S drive disappeared." | S 盘不见了 | Are you in the office, or working from home today? |
| "It's got a red X on it." | 盘符上有个红叉 | Does it open if you double-click it, or does it give an error? |
| "It says the network path wasn't found." | 提示找不到网络路径 | Are you connected to the VPN right now? |
| "It was there yesterday." | 昨天还在 | Did your laptop restart or install updates overnight? |

### 换成 Teams 或邮件

在 Teams 聊天里，一条消息只问一件事。路径这种需要准确的东西，打字发过去比口头说清楚得多：

> Alex: Hi Emily, sorry about the missing drive. Are you in the office or at home today?
>
> Alex: Got it. Could you check if the VPN says Connected?
>
> Alex: Thanks. Now open File Explorer and click "This PC." Do you see the S drive there?
>
> Alex: Okay. Could you try typing `\\fs01\shared` into the address bar and tell me what happens?

## 在家办公，"网很慢"

### 按这个顺序问

- 🔊 Is everything slow, or mostly certain apps?（S：是所有东西都慢，还是某几个应用）
- 🔊 Is it slow all day, or at certain times?（O：一整天都慢，还是某个时段）
- 🔊 When did you first notice it?（O：什么时候开始的）
- 🔊 Are you on Wi-Fi, or plugged in with a cable?（P：无线还是有线）
- 🔊 How far are you from the router?（P：离路由器多远）
- 🔊 Is it slow on your phone or other devices at home too?（排除法：别的设备也慢吗）
- 🔊 If you're allowed to disconnect from the VPN, does the page load any faster without it?（公司允许时，用获准在 VPN 外访问的页面比较）
- 🔊 Has anything changed at home, like a new router or more people using the Wi-Fi?（C：家里有什么变化）
- 🔊 Could you run a quick speed test for me?（E：用数字说话）
- 🔊 How is it affecting your work?（I：影响有多大）
- 🔊 Have you tried restarting your router?（T：试过重启路由器吗）

### 示范对话

#### 对话：早上特别慢（电话）

> **Agent:** Hi Aisha, it's Alex from IT. I'm calling about your ticket. You said the internet's been slow?
> **User (Aisha):** Yeah, it's been terrible. Teams calls are choppy, and SharePoint takes forever.
> **Agent:** Sorry to hear that. Is everything slow, or mostly Teams and SharePoint?
> **User (Aisha):** Mostly those. Netflix seems okay, honestly.
> **Agent:** Interesting. Is it slow all day, or at certain times?
> **User (Aisha):** Mornings are the worst. Like nine to eleven.
> **Agent:** Got it. Are you on Wi-Fi, or plugged in with a cable?
> **User (Aisha):** Wi-Fi. The router's downstairs, and I work in the spare room upstairs.
> **Agent:** Okay, that might be part of it. Our policy lets us test this company help page off the VPN. Can you compare how it loads with the VPN on and off?
> **User (Aisha):** Let me try… yeah, the help page loads way faster off the VPN.
> **Agent:** That's helpful. Could you reconnect and run the approved connection test from our help page?
> **User (Aisha):** It says 12 down, 3 up.
> **Agent:** Okay, that's on the low side for working from home. So just to recap, it's worst in the mornings, you're upstairs on Wi-Fi, and things speed up when you're off the VPN. Is that right?
> **User (Aisha):** Yep, that's it.
> **Agent:** Thanks. I'm going to check with our network team about VPN traffic in the mornings. In the meantime, would it be possible to work closer to the router, or use a cable for your calls?
> **User (Aisha):** I can move downstairs for calls. That's easy.

点评：

- "Is everything slow, or mostly Teams and SharePoint?" 是从宽到窄的第一问。所有东西都慢，多半是家里网络的问题；只有公司的应用慢，就要考虑 VPN。
- "Can you compare how it loads with the VPN on and off?" 用同一个获准访问的页面比较。结果能帮网络组判断要不要先查 VPN 路径。
- 请用户跑一次测速，拿到具体的数字。用户说"很慢"是感受，测速结果才是可以写进工单的证据。
- 最后的建议用的是 "would it be possible…"，因为是请用户改变工作习惯，所以说得更客气一点（第 11 章）。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是不是所有东西都慢 | Everything? | Is everything slow, or just certain apps? | Is it affecting everything, or mainly certain apps? |
| 问是一整天都慢还是某个时段 | All day? | Is it slow all day, or at certain times? | Have you noticed whether it's worse at certain times of day? |
| 请他测一下网速 | Speed test? | Could you run a quick speed test for me? | Would you mind running a speed test and sending me the results? |
| 问别的设备是不是也慢 | Phone too? | Is it slow on your phone too? | Are other devices at home having the same issue? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "Teams keeps freezing on me." | Teams 老是卡 | Is it the video, the audio, or both? |
| "It's super laggy." | 特别卡，反应很慢 | Is it slow to load things, or slow to respond when you click? |
| "Everyone's home this week." | 这周家里人都在 | That could add up. Are a lot of devices using the Wi-Fi at the same time? |
| "It's fine at night." | 晚上就没事 | Okay, so it's mainly during the workday, right? |

### 换成 Teams 或邮件

"网很慢"的工单信息通常很少。回一封邮件把问题一次问齐，也给对方留一个打电话的选项：

> Hi Aisha,
>
> Thanks for the ticket. To figure out where the slowdown is coming from, could you let me know:
>
> 1. Is everything slow, or mainly certain apps like Teams or SharePoint?
> 2. Is it worse at certain times of day?
> 3. Are you on Wi-Fi or a cable?
> 4. Could you run the approved connection test from our help page and tell me the download and upload speeds?
>
> If it's easier to talk it through, just reply with a good time and I'll give you a call.
>
> Thanks,
>
> Alex

## 练一练

**练习 1：用排除法。** 每种情况，问一个能帮你决定先查哪里的问题。

1. VPN 连不上，你想先排除家里或酒店网络的问题
2. 网络盘不见了，你想先排除 VPN 的问题
3. 网页打开很慢，你想对比连着 VPN 和断开 VPN 的表现。公司允许断开 VPN，这个网页也获准在 VPN 外访问
4. 座位上的 Wi-Fi 老断，你想看看是不是电脑本身的问题

<details markdown="1"><summary>参考说法</summary>

1. Can you get to regular websites, like google.com?（或者 Does it connect if you switch to your phone's hotspot?）
2. What status does your VPN app show right now?
3. Can you compare how the page loads with the VPN on and off?
4. Does it stay connected if you plug into the dock?（或者 Does it happen in other parts of the building too?）

</details>

**练习 2：把用户的话问清楚。** 用户说了一句很模糊的话，用二选一接着问。

1. "The Wi-Fi's flaky."
2. "It's super laggy."
3. "My drive's gone."
4. "The VPN's being weird."

<details markdown="1"><summary>参考说法</summary>

1. Is it dropping completely, or just getting really slow?
2. Is it slow to load things, or slow to respond when you click?
3. Is it missing completely, or is there a red X on it?
4. Does it not connect at all, or does it connect and then drop?

</details>

**练习 3：下一个问什么？** 根据用户的回答，说出你的下一个问题。

1. "Nothing loads, not even Google."
2. "It says I'm on Brightline-Guest."
3. "It's way faster when I'm off the VPN."
4. "Typing the path works. I can see the folders."

<details markdown="1"><summary>参考说法</summary>

1. 可以先查普通网络：Are you at home, or somewhere else, like a hotel? 或者 Did a sign-in page pop up when you joined the Wi-Fi?
2. 先征得同意，再动手：Okay. Can I switch you back to Brightline-Corp?
3. 继续收集信息：Is it slow all day, or at certain times? 或者 Could you run a quick speed test for me?
4. 路径能用，可以先查盘符映射：Can I check the drive mapping so it shows up as S again?

</details>

## 上班试试

今天碰到任何网络问题，先问一句 "Can you get to regular websites?"，再至少问一个排除法的问题，比如 "Does it work if you…?"。下班前回想一下，今天哪一个问题排除的范围最大。

## 记忆卡片

| 中文意思 | English | 对方可能的回答 |
|---|---|---|
| 点"连接"以后会怎么样？ | What happens when you click Connect? | It says "Connection failed." |
| 是报错，还是一直在转圈？ | Does it give you an error, or does it just keep spinning? | It just keeps spinning. |
| 普通网站能打开吗，比如 google.com？ | Can you get to regular websites, like google.com? | No, nothing loads. |
| 您是在家，还是在别的地方，比如酒店或咖啡馆？ | Are you at home, or somewhere else, like a hotel or a coffee shop? | I'm at a hotel this week. |
| 换成手机热点能连上吗？ | Does it connect if you switch to your phone's hotspot? | Yeah, that works. |
| 是完全断开，还是只是变得很慢？ | Is it dropping completely, or just getting really slow? | It drops completely. |
| 您坐在楼里哪个位置？ | Where in the building are you sitting? | Third floor, east side. |
| 是整栋楼都这样，还是只有您的座位？ | Does it happen everywhere in the building, or just at your desk? | Just at my desk. |
| 上面显示您连的是哪个网络？ | Which network does it say you're connected to? | Brightline-Guest. |
| 插上扩展坞用有线，能保持连接吗？ | Does it stay connected if you plug into the dock? | Yes, it's fine on the cable. |
| 打开文件资源管理器，点"此电脑"，您看到什么？ | When you open File Explorer and click "This PC," what do you see? | Just my C drive. |
| 是完全不见了，还是上面有个红叉？ | Is it missing completely, or is there a red X on it? | There's a red X. |
| 您的 VPN 软件现在显示什么状态？ | What status does your VPN app show right now? | It says "Disconnected." |
| 能试试在地址栏里直接输入完整路径吗？ | Can you try typing the full path into the address bar? | Okay, I can see the folders now. |
| 是所有东西都慢，还是主要是某几个应用？ | Is everything slow, or mostly certain apps? | Mostly Teams and SharePoint. |
| 是一整天都慢，还是某些时候？ | Is it slow all day, or at certain times? | Mornings are the worst. |
| 如果允许断开 VPN，这个页面会快一点吗？ | If you're allowed to disconnect from the VPN, does the page load any faster without it? | Yeah, way faster. |
| 能帮我测一下网速吗？ | Could you run a quick speed test for me? | It says 12 down, 3 up. |

## 小结

网络问题的原因可能在好几层，最省事的办法是排除法：普通网站能不能打开、换个网络行不行、断开 VPN 快不快、直接输入路径能不能打开。每次只换一个条件，看问题跟着谁走。用户的描述常常很模糊，用二选一问清楚：断开还是变慢，没了还是有红叉，全都慢还是部分慢。能让用户描述他看到的，就别让他下判断；能拿到测速数字，就别只靠"很慢"两个字。
