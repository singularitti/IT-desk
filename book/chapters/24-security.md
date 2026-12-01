# 第 24 章　安全事件

安全事件的电话，常常一开头对方就很紧张："我好像点了一个不该点的链接。"这时候你怎么问，影响很大。问得像在追责，对方会下意识地少说一点，可你偏偏需要他把每个细节都说出来：点了什么、输没输密码、什么时候、之后又发生了什么。

所以这一章的问句有几个共同点：语气平静，不带指责；按时间顺序，一件一件问具体；该快的地方要快，因为拖得越久，风险越大。另外有两条规矩，每个场景都一样：**永远不问密码，永远不问验证码。** 需要改密码时，让用户自己改，并且告诉他不用把新密码告诉你。

具体怎么处理、要转给谁、多快转，各个公司的规定不一样，很多公司要求这类事情马上转给安全团队。下面的对话里，Alex 问完关键的问题就会转交，你按自己公司的规定来。

## 点了钓鱼链接，或者输了密码

### 按这个顺序问

用户打这种电话，最怕被骂。开口第一句先谢谢他及时报告，再请他从头讲一遍。

- 🔊 Thanks for letting us know so quickly. Can you walk me through what happened?（S：先谢谢他，再请他从头讲）
- 🔊 Who was the email from, and what did it say?（S：邮件的内容）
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
> **Agent:** Great, you caught it early. Can you change your password right now while I'm on the line? You don't need to tell me the new one. Just let me know when it's done.
> **User (Dave):** Okay… done.
> **Agent:** Perfect. Have you gotten any sign-in prompts on your phone since you typed your password?
> **User (Dave):** Actually, yeah. One from Authenticator. I didn't approve it.
> **Agent:** Good call, that was exactly the right thing to do. I'm signing you out of all your sessions, so you'll need to sign back in, and I'm passing this to our security team so they can check your account. Can you use the Report button in Outlook to report the email? That sends it straight to them.
> **User (Dave):** Sure. Am I in trouble?
> **Agent:** Not at all. You reported it fast, and that's exactly what we want people to do.

点评：

- 第一句话先谢谢对方："thanks for calling right away. That really helps."。用户越不紧张，说得越完整。
- "Did the page ask you to sign in, or enter any information?" 是整通电话最关键的问题。Alex 没有问 "Did you give them your password?"，他问的是那个页面让他做了什么。问页面，不问人，Dave 就更容易说实话。
- Dave 承认输了密码，Alex 接的第一句是 "thanks for telling me. That happens to a lot of people."，没有半句责怪。
- 改密码时特意说了 "You don't need to tell me the new one."。密码只有用户自己知道，IT 也不例外。
- "Have you gotten any sign-in prompts on your phone since you typed your password?" 骗到密码的人往往会马上试着登录，用户手机上就会弹出验证请求。这个问题能判断事情有没有更进一步。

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
| "Am I going to get in trouble?" | 我会不会有麻烦 | Not at all, you reported it fast. Did you click anything else in the email? |
| "I already deleted it." | 我已经删了 | That's okay. Can you check your Deleted Items folder? It might still be there. |

### 换成 Teams 或邮件

同一封钓鱼邮件往往会发给很多人。发现以后，可以在 Teams 里问问其他收件人。留意最后两句，它们让对方不用担心说出来会被责怪：

> Alex: Hi Megan, Alex from IT here. Quick question: did you get an email this morning saying your mailbox is full?
>
> Alex: If you did, please don't click the link. Could you let me know if you opened it or entered any information? No problem either way. We just want to make sure your account is safe.

## 收到异常登录提醒

### 按这个顺序问

有时是用户收到一封"异常登录"的提醒邮件来问你，有时是安全系统发现了可疑的登录，你主动去找用户。两种情况要弄清楚的都是同一件事：那次登录是不是他本人。要注意，那封提醒邮件本身也可能是钓鱼邮件，所以先问清楚它是从哪儿来的。

- 🔊 What does the alert say, exactly?（E：提醒的原文）
- 🔊 Did it come from an address you recognize, or from somewhere else?（先判断提醒是不是真的）
- 🔊 Have you clicked anything in that alert yet?（T：已经做过什么）
- 🔊 Are you traveling right now, or using a VPN?（P：人在哪儿）
- 🔊 Did you sign in on a new device or browser recently?（C：最近有什么变化）
- 🔊 Do you check your work email on any personal devices?（P：用哪些设备）
- 🔊 Does the time on the alert match when you were working?（O：时间对不对得上）
- 🔊 Have you gotten any sign-in prompts you didn't start yourself?（关键：有没有不是自己发起的验证）
- 🔊 Have you noticed anything odd in Outlook, like emails you didn't send?（S：别的异常）
- 🔊 Is it okay if I sign you out of all your sessions? You'll need to sign back in everywhere.（先问，再说原因）

### 示范对话

#### 对话：系统发现了可疑登录（Teams 语音）

> **Agent:** Hi Aisha, it's Alex from the IT Service Desk. Do you have a couple of minutes? It's about a sign-in on your account.
> **User (Aisha):** Oh. Sure. Is something wrong?
> **Agent:** Nothing to panic about. Our system flagged a sign-in attempt from Brazil about an hour ago. Are you traveling right now, or using a VPN?
> **User (Aisha):** No, I'm at home in Chicago.
> **Agent:** Okay, thanks. Do you check your work email on any personal devices, like a tablet?
> **User (Aisha):** Just my phone.
> **Agent:** Got it. Have you gotten any sign-in prompts on your phone today that you didn't start yourself?
> **User (Aisha):** Hmm, actually, yes. One popped up while I was making lunch. It asked for a number, but there wasn't one anywhere, so I just closed it.
> **Agent:** That was exactly the right call. It means someone may have your password, but they couldn't get past that step. Is it okay if I sign you out of all your sessions? You'll need to sign back in on your laptop and phone.
> **User (Aisha):** Yeah, of course.
> **Agent:** Thanks. Done. Now, could you change your password? I'll stay on the line.
> **User (Aisha):** Okay… it's changed.
> **Agent:** Great. Last question. Have you noticed anything odd in Outlook, like emails in your Sent folder that you didn't write?
> **User (Aisha):** Let me look… no, nothing weird.
> **Agent:** Okay, good. I'm passing this to our security team, and they'll review your account today. If you get any more prompts you didn't start, tap Deny and call us right away, okay?
> **User (Aisha):** Will do. Thanks, Alex.

点评：

- 主动打给用户时，先说自己是谁、为什么打来，再问对方方不方便："Do you have a couple of minutes? It's about a sign-in on your account."
- "Nothing to panic about." 先让对方放下心，再说事情。语气平静，但不隐瞒。
- Aisha 说自己点了 Approve，Alex 接的第一句是 "thanks for telling me. That helps a lot."，没有问"你为什么要点"。她说出了实情，这件事才能及时处理。
- "Is it okay if I sign you out of all your sessions? You'll need to sign back in…" 先问，再说原因，这里的原因就是这一步会带来什么麻烦。对方心里有数，配合起来也痛快。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是不是在出差 | Are you traveling? | Are you traveling right now, or using a VPN? | Just to rule things out, are you traveling at the moment, or connected to a VPN? |
| 问有没有用新设备登录 | New device? | Did you sign in on a new device recently? | Have you set up your work email on any new devices lately? |
| 问有没有不是自己发起的验证请求 | Any strange prompts? | Have you gotten any sign-in prompts you didn't start yourself? | Have you received any sign-in requests on your phone that you weren't expecting? |
| 请求把他所有的登录都退出 | I'll sign you out. | Is it okay if I sign you out of all your sessions? | Would it be okay if I signed you out everywhere? You'll just need to sign back in. |
| 问邮箱有没有异常 | Anything weird in Outlook? | Have you noticed anything odd in Outlook? | Have you seen anything unusual in Outlook, like messages you didn't send? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "How do I know you're really from IT?" | 我怎么知道你真是 IT 的 | That's a great question. Would you like to hang up and call the service desk number on the intranet? |
| "I got an email saying someone signed in from Russia." | 我收到邮件，说有人在俄罗斯登录了我的账号 | Okay, don't click anything in it yet. Could you forward it to me as an attachment? |
| "Oh, that was probably me on the VPN." | 那可能是我连了 VPN | Got it. Was it the company VPN, or a personal one? |
| "I typed in the number it showed me." | 我输了它显示的那个数字 | Okay, thanks for telling me. Where did you see that number? On a web page you opened from an email? |
| "I don't really use email on my phone." | 我手机上不怎么看邮件 | Okay. Do you have the Outlook app on your phone, or just Authenticator? |

表里第一行值得多说两句。用户怀疑你是冒充的，说明他的安全意识很好，要肯定他，并且主动告诉他怎么核实：挂掉电话，打公司内网上公布的服务台号码。

### 换成 Teams 或邮件

联系不上用户时，可以先发一封邮件。最后一句很要紧：告诉用户 IT 永远不会问他的密码和验证码。以后就算有人冒充 IT，他也更容易识破。

> **Subject:** Unusual sign-in on your account – please check
>
> Hi Aisha,
>
> Our system flagged a sign-in to your account from outside the US at around 11:40 this morning. Could you let me know if you're traveling or using a VPN right now? Also, have you received any sign-in prompts on your phone today that you didn't start yourself?
>
> If anything looks off, please call the Service Desk right away at the number on the intranet. We'll never ask for your password or a verification code.
>
> Thanks,
> Alex

## 手机上不停弹出验证请求

### 按这个顺序问

手机上一个接一个地弹出 Authenticator 的验证请求，用户自己又没在登录，这通常说明有人已经拿到了他的密码，正在一遍遍地试，就等他哪次手一滑点了"批准"。这时候先别急着提问，第一句话先提醒他：一个都别批准。说完这句，再开始问。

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
> **Agent:** Okay. Just tap Deny, or ignore it. Have you approved any of them, even by accident?
> **User (Raj):** No, I've been denying them.
> **Agent:** Good, that's exactly right. When did the first one come in?
> **User (Raj):** Maybe half an hour ago? I've gotten like eight.
> **Agent:** Got it. What does the notification show? Is it asking you to enter a number, or just to approve?
> **User (Raj):** It says "Are you trying to sign in?" and there's a box for a number. And it says Ohio. I'm in Texas.
> **Agent:** That's really helpful, thanks. It sounds like someone has your password and is trying to get in. They can't, as long as nobody approves the prompts. Can you change your password now, while I'm on the line? Don't tell me what it is.
> **User (Raj):** Okay… done. Wow. How did they get my password?
> **Agent:** That's what our security team will look into. Have you gotten any strange emails lately, like a sign-in page or a shared file you weren't expecting?
> **User (Raj):** Hmm, there was one about a shared invoice on Monday. I clicked it, but nothing really opened.
> **Agent:** Okay. Did that page ask you to sign in?
> **User (Raj):** I think so. I typed my password, and then it showed an error.
> **Agent:** Okay, that's probably how. Thanks for remembering that. I'm passing all this to security now. If the prompts keep coming after the password change, call us right back, okay?

点评：

- 第一句话就是最要紧的提醒："don't approve any of them."，然后才开始问。安全事件里，先把风险挡住，再慢慢查。
- "Have you approved any of them, even by accident?" 加了 "even by accident"，对方就算点过，也比较容易说出来。
- "What does the notification show?" 请 Raj 描述他看到的东西。他说出 "Ohio"，一下子就确认了登录的人不是他。第 14 章讲的就是这种问法。
- 最后交代了下一步："If the prompts keep coming…, call us right back"。用户知道接下来该怎么做，会安心很多。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是不是现在还在弹 | Still happening? | Are you getting them right now? | Are the notifications still coming in at the moment? |
| 问有没有批准过 | Did you approve any? | Have you approved any of them, even by accident? | Do you think you might have approved one by mistake? |
| 问通知上显示什么 | What does it say? | What does the notification show? | Could you tell me what the notification says, including any location? |
| 问第一个是什么时候来的 | When did it start? | When did the first one come in? | Do you remember roughly when the first one arrived? |
| 告诉他别批准 | Don't approve them. | Just tap Deny, or ignore it. | Please don't approve any of them. It's fine to tap Deny or just ignore them. |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "My phone keeps buzzing with sign-in stuff." | 手机一直震，全是登录提示 | Are they from Authenticator? Please don't approve any of them. |
| "I've been tapping Deny on all of them." | 我全都点了拒绝 | That's exactly right. When did the first one come in? |
| "It wants a number, but there's no number on my screen." | 它让我输一个数字，可我屏幕上根本没有数字 | That means it's not you signing in. Can you tap Deny for me? |
| "Is my account hacked?" | 我的账号是不是被盗了 | Someone may have your password, but they can't get in unless a prompt is approved. Have you approved any? |
| "I'm not near my laptop right now." | 我现在不在电脑旁边 | No problem. Can you open a browser on your phone and type in the address of our password page yourself? Please don't use a link from an email. |

表里第三行要解释一下。现在很多公司的验证会要求用户输入一个数字，这个数字显示在他正在登录的那个屏幕上。用户没在登录，屏幕上自然没有数字，这正好说明登录的人不是他。

### 换成 Teams 或邮件

用户在 Teams 里报告时，回复的第一条消息同样是先提醒，再提问：

> Alex: Thanks for letting us know. Please don't approve any of those prompts. Just tap Deny or ignore them.
>
> Alex: Two quick questions:
>
> 1. About when did they start?
> 2. Have you approved any of them, even by accident?
>
> Alex: I'm going to call you on Teams in a minute so we can change your password together.

## 电脑或手机丢了

### 按这个顺序问

设备丢了，用户最担心的往往是会不会被追究，IT 最担心的是里面的数据会不会泄露。这两件事可以一起照顾到：先安抚，再问清楚什么时候、在哪儿丢的，设备当时有没有锁，然后尽快远程锁定。远程锁定之前，记得先问一声，并告诉对方找回来以后可以解锁。

- 🔊 Is it your work laptop, your work phone, or a personal phone with work apps on it?（S：丢的是什么）
- 🔊 When did you last have it?（O：最后一次见到是什么时候）
- 🔊 Where were you when you last had it?（P：在哪儿）
- 🔊 Do you think it was lost, or stolen?（丢了还是被偷了）
- 🔊 Do you remember if it was locked?（当时有没有锁）
- 🔊 Were you signed in to anything sensitive, like email or the finance system?（I：可能有什么影响）
- 🔊 Is it okay if we lock it remotely? If it turns up, we can unlock it.（先问，再说原因）
- 🔊 Do you have another device you can work on in the meantime?（I：今天怎么工作）
- 🔊 What's the best number to reach you today?（联系方式）

### 示范对话

#### 对话：电脑落在了网约车上（电话）

> **User (Paul):** Hi, I think I left my work laptop in an Uber. I'm kind of freaking out.
> **Agent:** Okay, that's stressful, but you did the right thing by calling. We'll take care of it. When did you last have it?
> **User (Paul):** About forty minutes ago. I got out in front of the office and only noticed when I got to my desk.
> **Agent:** Got it. Have you been able to reach the driver through the app?
> **User (Paul):** I sent a message, but he hasn't answered.
> **Agent:** Okay. Do you remember if the laptop was locked? Was the lid closed?
> **User (Paul):** Yeah, it was in my bag. It always asks for my PIN when I open it.
> **Agent:** Good, that helps a lot. Were you signed in to anything sensitive before you closed it?
> **User (Paul):** Just email and Teams, I think.
> **Agent:** Okay. Is it okay if we lock the laptop remotely? If the driver brings it back, we can unlock it in a few minutes.
> **User (Paul):** Yes, please.
> **Agent:** Done. It'll lock as soon as it connects to the internet. Do you have another device you can work on today?
> **User (Paul):** Not really. I have meetings all afternoon.
> **Agent:** No problem. Can you come down to the IT desk? We'll set you up with a loaner. And what's the best number to reach you today?
> **User (Paul):** My cell, the one I'm calling from.

点评：

- "that's stressful, but you did the right thing by calling." 先安抚，再开始问。丢了电脑的人通常很慌，也怕被追究。
- "Do you remember if the laptop was locked?" 这个问题决定了风险有多大。Alex 没有问 "Did you lock it?"，那样听起来像在检查他做得对不对。用 "Do you remember if…" 问的是当时的状态，对方回答起来没有压力。
- 远程锁定之前先问许可，还告诉他这一步可以撤销："we can unlock it in a few minutes"。对方知道不会有损失，就很容易同意。
- 问完风险，Alex 想到他下午还要开会，主动提出借他一台电脑。问影响（I）不只是为了排优先级，也是为了帮对方把工作接上。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问最后一次见到是什么时候 | When did you last see it? | When did you last have it? | Do you remember when you last had it with you? |
| 问是丢了还是被偷了 | Lost or stolen? | Do you think it was lost, or stolen? | Do you have any sense of whether it was lost or taken? |
| 问当时有没有锁 | Was it locked? | Do you remember if it was locked? | Do you know if the screen was locked when you last had it? |
| 请求远程锁定 | We'll lock it. | Is it okay if we lock it remotely? | Would it be okay if we locked it remotely for now? We can unlock it if it turns up. |
| 问有没有别的设备 | Another device? | Do you have another device you can use today? | Is there another device you can work on in the meantime? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "I'm kind of freaking out." | 我有点慌 | That's totally understandable. When did you last have it? |
| "Someone took my bag at the airport." | 有人在机场拿走了我的包 | I'm sorry, that's awful. Was your laptop in the bag, or your phone too? |
| "I might have left it at a restaurant." | 可能落在餐厅了 | Have you been able to call them? If they find it, we can unlock it. |
| "Do I need to file a police report?" | 我需要报警吗 | It depends on our policy, and I'll check for you. Do you think it was stolen, or just misplaced? |
| "Will I have to pay for it?" | 我得赔吗 | Let's make sure your data's safe first. Do you remember if it was locked? |

表里最后一行，Alex 没有回答赔不赔的问题。这种事通常由经理和 HR 决定，客服不要随口许诺，先把眼前最要紧的事办了。

### 换成 Teams 或邮件

处理完以后，发一封邮件把情况写下来，同时请对方有了消息就告诉你：

> **Subject:** Your missing laptop – INC0012345
>
> Hi Paul,
>
> Just following up on your missing laptop. We sent a remote lock at 2:15 p.m., so your data will be protected as soon as the laptop connects to the internet.
>
> Could you let me know if you hear back from the driver? If the laptop turns up, just bring it to the IT desk and we'll unlock it for you. In the meantime, you can keep using the loaner.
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

- 第 1 句可以改成：What does the notification show?（请对方描述看到的东西，而不是把验证码念出来。）
- 第 2 句可以改成：Can you change your password while I'm on the line?

第 3、4、5 句都没问题。

</details>

**练习 3：先说哪一句？** 用户说："My phone keeps buzzing with sign-in prompts." 下面两句，你应该先说哪一句？为什么？

1. When did the first one come in?
2. Please don't approve any of them.

<details markdown="1"><summary>看答案</summary>

先说第 2 句。安全事件里，先把风险挡住，再开始问。要是用户在你提问的时候手一滑点了批准，后面的问题就都来不及了。

</details>

**练习 4：看回答，想问句。** 下面是用户的回答，你刚才问的是什么？

1. "Yeah, I typed in my email and password."
2. "About twenty minutes ago."
3. "No, I've been denying them."
4. "It was in my bag, and it needs my PIN."
5. "No, I'm at home in Chicago."

<details markdown="1"><summary>看答案</summary>

1. Did the page ask you to sign in or enter any information?
2. About what time was this?（或者 When did you last have it?）
3. Have you approved any of them, even by accident?
4. Do you remember if it was locked?
5. Are you traveling right now, or using a VPN?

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
| 您现在在出差，还是连着 VPN？ | Are you traveling right now, or using a VPN? | Neither. I'm at home. |
| 有没有收到不是您自己发起的登录验证？ | Have you gotten any sign-in prompts you didn't start yourself? | Actually, yes, one this morning. |
| 我把您所有的登录都退出，可以吗？您得在各个地方重新登录。 | Is it okay if I sign you out of all your sessions? You'll need to sign back in everywhere. | Sure, go ahead. |
| 有没有点过批准，哪怕是不小心？ | Have you approved any of them, even by accident? | No, I've been denying them. |
| 通知上显示了什么？ | What does the notification show? | It says Ohio. I'm in Texas. |
| 它是让您输一个数字，还是只让您点批准？ | Is it asking you to enter a number, or just to approve? | There's a box for a number. |
| 您最后一次见到它是什么时候？ | When did you last have it? | About forty minutes ago. |
| 您记得它当时锁着吗？ | Do you remember if it was locked? | Yeah, it needs my PIN. |
| 我们远程把它锁上，可以吗？找回来以后可以解锁。 | Is it okay if we lock it remotely? If it turns up, we can unlock it. | Yes, please. |
| 今天您有别的设备可以用吗？ | Do you have another device you can work on in the meantime? | Not really. |

## 小结

安全事件的电话，语气要平静，问法不能带指责：问那个页面让他做了什么，不问他把密码给了谁；问"有没有点过，哪怕是不小心"，对方才肯说实话。先挡住风险，再开始排查：手机不停弹验证请求，第一句话就是"一个都别批准"；设备丢了，尽快远程锁定。永远不问密码，永远不问验证码，改密码让用户自己改。最后按公司规定，把情况转给安全团队。
