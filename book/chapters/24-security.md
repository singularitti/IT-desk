# 第 24 章　安全事件

安全事件的电话，常常一开头对方就很紧张："我好像点了一个不该点的链接。"这时候你怎么问，影响很大。问得像在追责，对方会下意识地少说一点，可你偏偏需要他把每个细节都说出来：点了什么、输没输密码、什么时候、之后又发生了什么。

所以这一章的问句有几个共同点：语气平静，不带指责；按时间顺序，一件一件问具体；该快的地方要快，因为拖得越久，风险越大。另外有两条规矩，每个场景都一样：**永远不问密码，永远不问验证码。** 需要改密码时，让用户自己改，并且告诉他不用把新密码告诉你。

具体怎么处理、要转给谁、多快转，各个公司的规定不一样，很多公司要求这类事情马上转给安全团队。下面的对话里，Alex 问完关键的问题就会转交，你按自己公司的规定来。

## 点了钓鱼链接，或者输了密码

### 按这个顺序问

用户打这种电话，最怕被骂。开口第一句先谢谢他及时报告，再请他从头讲一遍。

- 🔊 Thanks for letting us know so quickly. Can you walk me through what happened?（S：先谢谢他，再请他从头讲）
- 🔊 What sender does the email show, and what does it say?（S：邮件显示的发件人和内容）
- 🔊 Do you still have the email, or did you delete it?（留住证据）
- 🔊 When you clicked the link, what did you see?（让用户描述他看到的）
- 🔊 Did the page ask you to sign in or enter any information?（最关键的一问）
- 🔊 Did you open any attachments or download anything?（有没有下载文件）
- 🔊 About what time was this?（O：大概几点）
- 🔊 Have you gotten any sign-in prompts on your phone since then?（有没有后续的登录尝试）
- 🔊 Have you noticed anything odd since then, like emails you didn't send?（S：别的异常）
- 🔊 Can you change your password right now while I'm on the line? You don't need to tell me the new one.（请他自己改密码）

### 示范对话

#### 对话：在假的登录页面上输了密码（电话）

> **User (Dave):** Hi, um, I think I just did something really dumb. I clicked a link in an email, and I'm pretty sure it was fake.
> **Agent:** Okay, thanks for calling right away. That really helps. We'll take care of it together. Can you walk me through what happened?
> **User (Dave):** So I got an email saying my mailbox was full and I had to verify my account. It had our logo and everything.
> **Agent:** Got it. Do you still have the email, or did you delete it?
> **User (Dave):** It's still in my inbox.
> **Agent:** Good, leave it there for now. When you clicked the link, what did you see?
> **User (Dave):** A Microsoft sign-in page. It looked totally normal.
> **Agent:** Okay. Did the page ask you to sign in, or enter any information?
> **User (Dave):** Yeah. I typed in my email and my password. Then it just went blank. That's when I realized.
> **Agent:** Okay, thanks for telling me. That happens to a lot of people. These pages are made to look real. About what time was this?
> **User (Dave):** Maybe ten minutes ago?
> **Agent:** Thanks for calling so quickly. I've alerted Security. Can you open our company portal yourself and change your password while I'm on the line? Just let me know when it's done.
> **User (Dave):** Okay… done.
> **Agent:** Perfect. Have you gotten any sign-in prompts on your phone since you typed your password?
> **User (Dave):** Actually, yeah. One from Authenticator. I denied it.
> **Agent:** Good call. Deny and report any other prompts you didn't start. Security is checking your account and will revoke your sign-in sessions. You may need to sign back in. Can you report the email using the Report button in Outlook? That's our company's reporting process.
> **User (Dave):** Sure. Am I in trouble?
> **Agent:** You did the right thing by reporting it right away.

点评：

- 第一句话先谢谢对方："thanks for calling right away. That really helps."。用户越不紧张，说得越完整。
- "Did the page ask you to sign in, or enter any information?" 问的是那个页面让 Dave 做了什么。他更容易顺着回想当时的操作。
- Dave 承认输了密码，Alex 接的第一句是 "thanks for telling me. That happens to a lot of people."，没有半句责怪。
- 改密码时，请 Dave 自己打开熟悉的公司门户。用户只要告诉你是否改好了。
- "Have you gotten any sign-in prompts on your phone since you typed your password?" 可以找出更多需要报告的线索。邮件要走公司指定的举报渠道，Outlook 的 Report 按钮怎么处理举报取决于组织的设置。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 请他讲讲发生了什么 | What happened? | Can you walk me through what happened? | Could you tell me what happened, step by step? |
| 问页面有没有让他输入信息 | Did it ask you to sign in? | Did the page ask you to sign in or enter any information? | Do you remember if the page asked you for any details, like your sign-in info? |
| 问大概几点 | What time? | About what time was this? | Do you remember roughly what time this happened? |
| 请他马上改密码 | Change your password now. | Can you change your password right now while I'm on the line? | Would you mind changing your password now, while we're on the phone? |
| 安慰他 | It's okay. | Don't worry, it happens to a lot of people. | You did exactly the right thing by calling us right away. |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "I think I did something really dumb." | 我好像干了件蠢事 | No worries, we'll figure it out together. What happened? |
| "It looked totally real." | 看起来跟真的一模一样 | They usually do. What did the page ask you to do? |
| "I only typed my email, not my password." | 我只输了邮箱，没输密码 | Okay, good. What happened after you typed your email? |
| "Am I going to get in trouble?" | 我会不会有麻烦 | Thanks for reporting it so quickly. Did you click anything else in the email? |
| "I already deleted it." | 我已经删了 | That's okay. Can you check your Deleted Items folder? It might still be there. |

### 换成 Teams 或邮件

同一封钓鱼邮件往往会发给很多人。发现以后，可以在 Teams 里问问其他收件人。留意最后两句，它们让对方不用担心说出来会被责怪：

> Alex: Hi Megan, Alex from IT here. Quick question: did you get an email this morning saying your mailbox is full?
>
> Alex: If you did, please don't click the link. Could you report the email through our usual phishing-reporting process? Please also let us know if you opened the link or entered any information. That'll help Security check what happened.

## 收到异常登录提醒

### 按这个顺序问

有时是用户收到一封"异常登录"的提醒邮件来问你，有时是安全系统发现了可疑的登录，你主动去找用户。两种情况都需要核对那次登录是不是他本人。提醒邮件本身也可能是钓鱼邮件。看邮件显示的发件人可以收集线索，再通过公司认可的渠道核实提醒。如果怀疑账号已被他人使用，通过员工通讯录上的电话联系用户。请用户自行查服务台号码回拨，再按公司流程核实用户身份，然后处理账号。

- 🔊 What does the alert say, exactly?（E：提醒的原文）
- 🔊 What address does the alert show as the sender?（先记录提醒显示的发件地址）
- 🔊 Have you clicked anything in that alert yet?（T：已经做过什么）
- 🔊 Are you traveling right now? Are you connected to a VPN?（P：分别问人在哪儿、有没有连 VPN）
- 🔊 Did you sign in on a new device or browser recently?（C：最近有什么变化）
- 🔊 Do you check your work email on any personal devices?（P：用哪些设备）
- 🔊 Does the time on the alert match when you were working?（O：时间对不对得上）
- 🔊 Have you gotten any sign-in prompts you didn't start yourself?（关键：有没有不是自己发起的验证）
- 🔊 Have you noticed anything odd in Outlook, like emails you didn't send?（S：别的异常）
- 🔊 Is now a good time to revoke your sign-in sessions? You may need to sign back in.（先问方不方便，再提醒可能需要重新登录）

### 示范对话

Alex 拨了员工通讯录上的号码，留言请 Aisha 自行查服务台的号码回拨。下面是 Aisha 回拨时的对话。

#### 对话：系统发现了可疑登录（电话）

> **User (Aisha):** Hi, I got a voicemail from Alex in IT. I found this number on the intranet. This is Aisha.
> **Agent:** Hi Aisha, this is Alex. Thanks for calling back. Can we go through our usual identity check before we talk about the alert?
> **User (Aisha):** Sure, no problem.
> **Agent:** Thanks, you're verified. Our system flagged a sign-in attempt about an hour ago. It showed Brazil as the estimated location. Are you traveling right now? Are you connected to a VPN?
> **User (Aisha):** I'm at home, and I'm not on a VPN.
> **Agent:** Okay, thanks. Do you check your work email on any personal devices, like a tablet?
> **User (Aisha):** Just my phone.
> **Agent:** Got it. Have you gotten any sign-in prompts on your phone today that you didn't start yourself?
> **User (Aisha):** Hmm, actually, yes. One popped up while I was making lunch. It asked for a number, but there wasn't one anywhere, so I just closed it.
> **Agent:** Thanks for telling me. If it happens again, tap Deny and report it to the Service Desk. I've alerted Security. Is now a good time to revoke your sign-in sessions? You may need to sign back in.
> **User (Aisha):** Yeah, of course.
> **Agent:** Thanks. I've started that. Could you open our company portal yourself and change your password? I'll stay on the line.
> **User (Aisha):** Okay… it's changed.
> **Agent:** Great. Last question. Have you noticed anything odd in Outlook, like emails in your Sent folder that you didn't write?
> **User (Aisha):** Let me look… no, nothing weird.
> **Agent:** Thanks. I'll pass that along to Security so they can check what happened. If you get any more prompts you didn't start, tap Deny and call us right away, okay?
> **User (Aisha):** Will do. Thanks, Alex.

点评：

- 两边都要核实身份。Aisha 从内网自己找到服务台号码，确认打到了公司 IT。Alex 按公司流程核实了 Aisha 的身份，才说明登录详情并处理账号。
- "It showed Brazil as the estimated location." 系统显示的是估计位置。可以问出差和 VPN 的情况，交给安全团队结合登录记录核对。
- Aisha 说自己关掉了弹窗。Alex 先谢谢她，再告诉她下次直接拒绝并报告。
- "You may need to sign back in." 撤销登录会话可能要等一段时间才对各个应用生效。Alex 先提醒对方可能需要重新登录。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是不是在出差 | Are you traveling? | Are you traveling right now? | Could you tell me if you're traveling at the moment? |
| 问有没有用新设备登录 | New device? | Did you sign in on a new device recently? | Have you set up your work email on any new devices lately? |
| 问有没有不是自己发起的验证请求 | Any strange prompts? | Have you gotten any sign-in prompts you didn't start yourself? | Have you received any sign-in requests on your phone that you weren't expecting? |
| 问现在是否方便撤销登录会话 | Can I start signing you out? | Is now a good time to revoke your sign-in sessions? | Is now a good time to revoke your sign-in sessions? You may need to sign back in. |
| 问邮箱有没有异常 | Anything weird in Outlook? | Have you noticed anything odd in Outlook? | Have you seen anything unusual in Outlook, like messages you didn't send? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "How do I know you're really from IT?" | 我怎么知道你真是 IT 的 | That's a great question. Would you like to hang up and call the service desk number on the intranet? |
| "I got an email saying someone signed in from Russia." | 我收到邮件，说有人在俄罗斯登录了我的账号 | Please leave the links alone and report it through our usual phishing-reporting process. |
| "Oh, that was probably me on the VPN." | 那可能是我连了 VPN | Got it. Was it the company VPN, or a personal one? |
| "I typed in the number it showed me." | 我输了它显示的那个数字 | Okay, thanks for telling me. Where did you see that number? On a web page you opened from an email? |
| "I don't really use email on my phone." | 我手机上不怎么看邮件 | Okay. Do you have the Outlook app on your phone, or just Authenticator? |

表里第一行值得多说两句。用户怀疑你是冒充的，说明他的安全意识很好，要肯定他，并且主动告诉他怎么核实：挂掉电话，打公司内网上公布的服务台号码。

### 换成 Teams 或邮件

怀疑工作账号已被他人使用时，先按公司流程，通过员工通讯录上的电话联系用户。没接通时，可以按规定留一条简短的回拨留言。请对方自行查服务台号码，通话核实身份后再谈账号详情。

> Hi Aisha, this is Alex from IT. Please call the Service Desk as soon as you can. Use the number listed on the company intranet. Thanks.

## 手机上不停弹出验证请求

### 按这个顺序问

手机上一个接一个地弹出 Authenticator 的验证请求，用户自己又没在登录，有可能是别人在尝试登录他的账号。先请用户拒绝这些请求，并按公司规定报告，然后再问发生了什么。

- 🔊 Are you getting them right now, as we speak?（O：现在还在弹吗）
- 🔊 Have you approved any of them, even by accident?（关键：有没有点过批准）
- 🔊 When did the first one come in?（O：什么时候开始的）
- 🔊 How many have you gotten, roughly?（O：大概多少个）
- 🔊 What does the notification show? Is there a location on it?（让用户描述他看到的）
- 🔊 Is it asking you to enter a number, or just to approve?（让用户描述他看到的）
- 🔊 Were you signing in to anything when they started?（C：是不是他自己在登录）
- 🔊 Have you gotten any strange emails lately, like a sign-in page or a shared file you weren't expecting?（C：最近有没有可疑的邮件）
- 🔊 Did that page ask you to sign in?（追问一句）
- 🔊 Can you change your password now, while I'm on the line?（请他自己改密码）

### 示范对话

#### 对话：验证请求一个接一个（电话）

> **User (Raj):** Hey, my phone keeps buzzing with these Authenticator things. Like, every couple of minutes. I'm not signing in to anything.
> **Agent:** Okay, thanks for calling. First, don't approve any of them. Are you getting them right now?
> **User (Raj):** Yeah, another one just came in.
> **Agent:** Tap Deny on that one, too. I'll report this to Security. Have you approved any of them, even by accident?
> **User (Raj):** No, I've been denying them.
> **Agent:** Good, that's exactly right. When did the first one come in?
> **User (Raj):** Maybe half an hour ago? I've gotten like eight.
> **Agent:** Got it. What does the notification show? Is it asking you to enter a number, or just to approve?
> **User (Raj):** It says "Are you trying to sign in?" and there's a box for a number. And it says Ohio. I'm in Texas.
> **Agent:** That's really helpful, thanks. Someone may be trying to sign in. Security can check whether anyone got into the account. Can you open our company portal yourself and change your password while I'm on the line?
> **User (Raj):** Okay… done. Wow. How did they get my password?
> **Agent:** That's what our security team will look into. Have you gotten any strange emails lately, like a sign-in page or a shared file you weren't expecting?
> **User (Raj):** Hmm, there was one about a shared invoice on Monday. I clicked it, but nothing really opened.
> **Agent:** Okay. Did that page ask you to sign in?
> **User (Raj):** I think so. I typed my password, and then it showed an error.
> **Agent:** Thanks for remembering that. I'll pass that detail to Security. If the prompts keep coming after the password change, deny them and call us right back, okay?

点评：

- 第一句话就是最要紧的提醒："don't approve any of them."，然后才开始问。安全事件里，先把风险挡住，再慢慢查。
- "Have you approved any of them, even by accident?" 加了 "even by accident"，对方就算点过，也比较容易说出来。
- "What does the notification show?" 请 Raj 描述他看到的东西。通知显示的地点可以记下来交给安全团队，第 14 章讲的就是这种问法。
- 最后交代了下一步："If the prompts keep coming…, call us right back"。用户知道接下来该怎么做，会安心很多。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是不是现在还在弹 | Still happening? | Are you getting them right now? | Are the notifications still coming in at the moment? |
| 问有没有批准过 | Did you approve any? | Have you approved any of them, even by accident? | Do you think you might have approved one by mistake? |
| 问通知上显示什么 | What does it say? | What does the notification show? | Could you tell me what the notification says, including any location? |
| 问第一个是什么时候来的 | When did it start? | When did the first one come in? | Do you remember roughly when the first one arrived? |
| 请他拒绝并报告意外的验证请求 | Tap Deny. | If you didn't start it, tap Deny and report it. | Please deny any requests you didn't start and report them to the Service Desk. |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "My phone keeps buzzing with sign-in stuff." | 手机一直震，全是登录提示 | Are they from Authenticator? Please don't approve any of them. |
| "I've been tapping Deny on all of them." | 我全都点了拒绝 | That's exactly right. When did the first one come in? |
| "It wants a number, but there's no number on my screen." | 它让我输一个数字，可我屏幕上根本没有数字 | Were you trying to sign in? If not, tap Deny and report it. |
| "Is my account hacked?" | 我的账号是不是被盗了 | Security will check. Have you approved any of the prompts? |
| "I'm not near my laptop right now." | 我现在不在电脑旁边 | Can you open our company portal on your phone? |

表里第三行说的是电脑和手机之间的数字匹配。用户自己从电脑发起登录时，才把电脑屏幕显示的数字输到手机上。意外收到验证请求时，先拒绝并报告。

### 换成 Teams 或邮件

用户在 Teams 里报告时，回复的第一条消息同样是先提醒，再提问：

> Alex: Thanks for letting us know. Please tap Deny on any prompts you didn't start. I'll report this to Security.
>
> Alex: Two quick questions:
>
> 1. About when did they start?
> 2. Have you approved any of them, even by accident?
>
> Alex: I'll call you on Teams to walk you through changing your password in our company portal.

## 电脑或手机丢了

### 按这个顺序问

设备丢了，先安抚用户，再问清楚什么时候、在哪儿丢的，设备当时有没有锁。按公司规定尽快报告。能否远程锁定或擦除，要看设备、管理设置和审批权限。问清楚最后一次见到设备时的状态，安全团队才好决定下一步。

- 🔊 Is it your work laptop, your work phone, or a personal phone with work apps on it?（S：丢的是什么）
- 🔊 When did you last have it?（O：最后一次见到是什么时候）
- 🔊 Where were you when you last had it?（P：在哪儿）
- 🔊 Do you think it was lost, or stolen?（丢了还是被偷了）
- 🔊 Do you remember if it was locked?（当时有没有锁）
- 🔊 Were you signed in to anything sensitive, like email or the finance system?（I：可能有什么影响）
- 🔊 If it turns up, can you bring it to the IT desk before using it?（找回来后，先送服务台检查）
- 🔊 Do you have another device you can work on in the meantime?（I：今天怎么工作）
- 🔊 What's the best number to reach you today?（联系方式）

### 示范对话

#### 对话：电脑落在了网约车上（电话）

> **User (Paul):** Hi, I think I left my work laptop in an Uber. I'm kind of freaking out.
> **Agent:** That's stressful. You did the right thing by calling. When did you last have it?
> **User (Paul):** About forty minutes ago. I got out in front of the office and only noticed when I got to my desk.
> **Agent:** Got it. Have you been able to reach the driver through the app?
> **User (Paul):** I sent a message, but he hasn't answered.
> **Agent:** Okay. Do you remember if the laptop was locked when you last had it?
> **User (Paul):** Yeah, I locked the screen before I closed the lid and put it in my bag.
> **Agent:** Thanks, that helps. Were you signed in to anything sensitive before you locked it?
> **User (Paul):** Just email and Teams, I think.
> **Agent:** I'll report it to Security now. They'll check which remote actions this laptop supports and follow our lost-device process. If it turns up, can you bring it to the IT desk before using it?
> **User (Paul):** Sure, I can do that.
> **Agent:** Thanks. Do you have another device you can work on today?
> **User (Paul):** Not really. I have meetings all afternoon.
> **Agent:** No problem. Can you come down to the IT desk? We'll set you up with a loaner. And what's the best number to reach you today?
> **User (Paul):** My cell, the one I'm calling from.

点评：

- "that's stressful, but you did the right thing by calling." 先安抚，再开始问。丢了电脑的人通常很慌，也怕被追究。
- "Do you remember if the laptop was locked when you last had it?" 问的是最后一次见到电脑时的状态，能帮安全团队判断风险。电脑设置了 PIN，也要问清当时有没有锁屏。用 "Do you remember if…" 问，对方回答起来比较轻松。
- Alex 请 Paul 找回设备后先交给服务台检查。安全团队确认设备支持哪些远程措施，再按公司的授权流程处理。设备离线时，命令可能一直在等待，报告时要区分已发出和已完成。
- 问完风险，Alex 想到他下午还要开会，主动提出借他一台电脑。问影响（I）不只是为了排优先级，也是为了帮对方把工作接上。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问最后一次见到是什么时候 | When did you last see it? | When did you last have it? | Do you remember when you last had it with you? |
| 问是丢了还是被偷了 | Lost or stolen? | Do you think it was lost, or stolen? | Do you have any sense of whether it was lost or taken? |
| 问当时有没有锁 | Was it locked? | Do you remember if it was locked? | Do you know if the screen was locked when you last had it? |
| 请他找回来以后先送服务台 | Bring it to IT if you find it. | If it turns up, can you bring it to the IT desk? | If you find it, could you bring it to the IT desk before using it? |
| 问有没有别的设备 | Another device? | Do you have another device you can use today? | Is there another device you can work on in the meantime? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "I'm kind of freaking out." | 我有点慌 | That's totally understandable. When did you last have it? |
| "Someone took my bag at the airport." | 有人在机场拿走了我的包 | I'm sorry, that's awful. Was your laptop in the bag, or your phone too? |
| "I might have left it at a restaurant." | 可能落在餐厅了 | Have you been able to call them? Let us know if it turns up. |
| "Do I need to file a police report?" | 我需要报警吗 | It depends on our policy, and I'll check for you. Do you think it was stolen, or just misplaced? |
| "Will I have to pay for it?" | 我得赔吗 | I'll check who can answer that. Do you remember if the screen was locked? |

表里最后一行，Alex 没有回答赔不赔的问题。这种事通常由经理和 HR 决定，客服不要随口许诺，先把眼前最要紧的事办了。

### 换成 Teams 或邮件

处理完以后，发一封邮件把情况写下来，同时请对方有了消息就告诉你：

> **Subject:** Your missing laptop – INC0012345
>
> Hi Paul,
>
> Just following up on your missing laptop. Security has the report and is checking what actions we can take on this device.
>
> Could you let me know if you hear back from the driver? If the laptop turns up, please bring it to the IT desk before using it. In the meantime, you can keep using the loaner.
>
> Thanks,
> Alex

## 练一练

**练习 1：去掉追责的味道。** 下面的问题都可能让用户紧张，换个说法。

1. Did you give them your password?
2. Why did you approve it?
3. Didn't you lock your laptop?
4. You clicked the link, didn't you?

<details markdown="1"><summary>参考说法</summary>

1. Did the page ask you to sign in or enter any information?
2. Thanks for telling me. About what time was that?（先道谢，再问时间，不追问原因。）
3. Do you remember if it was locked?
4. Did you open the link, or just the email?

</details>

**练习 2：哪几句不能说？** 下面是客服在安全事件里可能说的话，哪几句越界了？越界的应该怎么说？

1. Can you read me the code on your screen?
2. What's your current password? I'll check if it's been leaked.
3. Can you change your password while I'm on the line?
4. You don't need to tell me the new one.
5. Is the notification asking you to enter a number?

<details markdown="1"><summary>看答案</summary>

第 1 句和第 2 句越界了。客服永远不问验证码，也不问密码，不管出于什么理由。

- 第 1 句可以改成：Is the notification asking you to enter a number?（只问它是不是让对方输入数字。）
- 第 2 句可以改成：Can you change your password while I'm on the line?

第 3、4、5 句都没问题。

</details>

**练习 3：先说哪一句？** 用户说："My phone keeps buzzing with sign-in prompts." 下面两句，你应该先说哪一句？为什么？

1. When did the first one come in?
2. Please deny any prompts you didn't start and report them to the Service Desk.

<details markdown="1"><summary>看答案</summary>

先说第 2 句。告诉用户眼下怎么处理弹窗，再问开始时间。

</details>

**练习 4：看回答，想问句。** 下面是用户的回答，你刚才问的是什么？

1. "Yeah, I typed in my email and password."
2. "About twenty minutes ago."
3. "No, I've been denying them."
4. "Yeah, I locked the screen before I put it in my bag."
5. "No, I'm at home."

<details markdown="1"><summary>看答案</summary>

1. Did the page ask you to sign in or enter any information?
2. About what time was this?（或者 When did you last have it?）
3. Have you approved any of them, even by accident?
4. Do you remember if the laptop was locked when you last had it?
5. Are you traveling right now?

</details>

## 上班试试

安全事件的电话，最容易慌的是开头。把本章四个场景的第一句话（先安抚或先提醒，再问第一个问题）各说五遍，说到不用想就能出口。另外，抽空看一下你们公司的安全事件流程：碰到钓鱼邮件、可疑登录、设备丢失，分别要转给谁，要多快转。

## 记忆卡片

| 中文意思 | English | 对方可能的回答 |
|---|---|---|
| 谢谢您这么快告诉我们。能从头讲讲发生了什么吗？ | Thanks for letting us know so quickly. Can you walk me through what happened? | I clicked a link in a weird email. |
| 邮件还在吗，还是已经删了？ | Do you still have the email, or did you delete it? | It's still in my inbox. |
| 您点开链接以后看到了什么？ | When you clicked the link, what did you see? | A Microsoft sign-in page. |
| 那个页面有没有让您登录，或者输入什么信息？ | Did the page ask you to sign in or enter any information? | Yeah, I typed my password. |
| 大概是几点的事？ | About what time was this? | Maybe ten minutes ago. |
| 我不挂电话，您现在改一下密码好吗？ | Can you change your password right now while I'm on the line? | Okay, give me a second. |
| 新密码不用告诉我。 | You don't need to tell me the new one. | — |
| 您现在在出差吗？ | Are you traveling right now? | No, I'm at home. |
| 有没有收到不是您自己发起的登录验证？ | Have you gotten any sign-in prompts you didn't start yourself? | Actually, yes, one this morning. |
| 现在方便撤销您的登录会话吗？您可能需要重新登录。 | Is now a good time to revoke your sign-in sessions? You may need to sign back in. | Sure, go ahead. |
| 有没有点过批准，哪怕是不小心？ | Have you approved any of them, even by accident? | No, I've been denying them. |
| 通知上显示了什么？ | What does the notification show? | It says Ohio. I'm in Texas. |
| 它是让您输一个数字，还是只让您点批准？ | Is it asking you to enter a number, or just to approve? | There's a box for a number. |
| 您最后一次见到它是什么时候？ | When did you last have it? | About forty minutes ago. |
| 您记得它当时锁着吗？ | Do you remember if it was locked? | Yeah, I locked the screen before I put it in my bag. |
| 找回来后，您能先把它送到服务台再使用吗？ | If it turns up, can you bring it to the IT desk before using it? | Sure, I can do that. |
| 今天您有别的设备可以用吗？ | Do you have another device you can work on in the meantime? | Not really. |

## 小结

安全事件的电话，先平静地问对方看到了什么、做过什么。遇到意外弹出的验证请求，先请对方拒绝并报告。设备丢了，尽快按公司流程转交，能采取哪些远程措施要看设备和授权。密码和验证码由用户自己输入。需要改密码时，请他自己打开公司门户操作。
