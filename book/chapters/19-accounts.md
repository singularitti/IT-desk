# 第 19 章　账号与权限

账号类的电话，大概是服务台最常接到的一类：密码过期了、账号被锁了、换了手机收不到验证、打不开同事共享的文件夹。这类问题都和安全有关。你一边要帮用户尽快回到工作中，一边要确认电话那头确实是本人，而且从头到尾不碰用户的密码和验证码。这一章的四个场景，问法都围着这两件事转。

核实身份的具体做法，每家公司都不一样。书里用的是员工号加经理的名字、柜台上看工牌、回拨到通讯录里的号码这几种，你按自己公司的规定替换就行。

## 密码过期或需要重置

### 按这个顺序问

- 🔊 What happens when you try to sign in?（S：登录时是什么情况）
- 🔊 Before we fix it, could I get your employee ID? It's just to verify your account.（核实身份，按公司规定）
- 🔊 And can you confirm your manager's name for me?（核实身份）
- 🔊 Does it say your password has expired, or that it's incorrect?（E：提示是"过期"还是"不对"）
- 🔊 Do you remember roughly when you last changed it?（C：上次改密码大概是什么时候）
- 🔊 Is it just your laptop, or are Outlook and Teams on your phone asking too?（P：哪些设备受影响）
- 🔊 Are you in the office, or working from home?（P：人在哪儿）
- 🔊 Have you tried the self-service reset page?（T：试过自助重置吗）
- 🔊 Is there anything urgent waiting on this, like a meeting?（I：有没有急事等着）
- 🔊 I'm sending a reset link to the mobile number on your profile. Did a text come through?（操作：发重置链接）
- 🔊 Can you try signing in with the new one now?（测试：用新密码登录）

### 示范对话

#### 对话：休假回来，密码过期了（电话）

> **Agent:** IT Service Desk, this is Alex. How can I help?
> **User (Tom):** Hey, so I just got back from vacation, and my laptop says my password expired. It won't let me in.
> **Agent:** Welcome back! That happens a lot after time off. Before we fix it, could I get your employee ID? It's just to verify your account.
> **User (Tom):** Sure, it's 30-77-15.
> **Agent:** Thanks, Tom. And can you confirm your manager's name for me?
> **User (Tom):** Linda Park.
> **Agent:** Perfect. So does the message say your password has expired, or that it's incorrect?
> **User (Tom):** It says "Your password has expired and must be changed." But when I try to change it, it says my old one is wrong.
> **Agent:** Okay, no worries. Have you tried the self-service reset page?
> **User (Tom):** No, I didn't know there was one.
> **Agent:** No problem. I'm sending a reset link to the mobile number on your profile. Did a text come through?
> **User (Tom):** Yep, just got it.
> **Agent:** Great. Open the link and pick a new password. You don't need to share it with me.
> **User (Tom):** Okay… done. It says it's been updated.
> **Agent:** Perfect. Can you try signing in on your laptop with the new one now? It might take a few seconds.
> **User (Tom):** I'm in!
> **Agent:** Awesome. Outlook and Teams might ask for the new password once, too. That's normal. Anything else I can help with?
> **User (Tom):** Nope, that's it. Thanks!

点评：

- 动手之前先核实身份，按公司规定问了员工号和经理的名字。问的时候补了一句原因："It's just to verify your account."，这就是第 11 章讲的"先问，再说原因"。
- "Does the message say your password has expired, or that it's incorrect?" 用二选一把两种情况分开：过期了就重置；提示不对，就要先弄清楚是不是记错了旧密码。
- "You don't need to share it with me." Alex 主动告诉用户不用说出新密码，这本身也是在给用户示范安全习惯。
- 最后提醒一句 Outlook 和 Teams 可能还会要一次新密码，免得用户以为又出了问题，再打一次电话。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问登录时是什么情况 | What happens? | What happens when you try to sign in? | Could you tell me what you see when you try to sign in? |
| 请他提供员工号 | Employee ID? | Could I get your employee ID? | Before we start, could you confirm your employee ID for me? |
| 问上次改密码的时间 | When did you change it? | When did you last change your password? | Do you remember roughly when you last changed your password? |
| 告诉他不用说出新密码 | No need to tell me. | You don't need to share your new password with me. | For security, please keep your new password to yourself. |
| 请他用新密码再登录 | Try again? | Can you try signing in with the new one? | Could you try signing in again with your new password? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "It's not taking my password." | 系统不认我的密码 | Does it say it's incorrect, or that it's expired? |
| "I think I fat-fingered it." | 我大概按错键了 | No problem. How many times did you try? |
| "The link they texted me is dead." | 短信里的链接打不开了 | Did you open it right away, or a while later? |
| "It keeps asking me for my password." | 它一直让我输密码 | Is that on your laptop, or in Outlook on your phone? |

### 换成 Teams 或邮件

用户进不了电脑时，常常会用手机上的 Teams 联系你。聊天里一条消息只问一件事（第 16 章）：

> Alex: Hi Tom, I saw your message about the expired password. Got a minute?
>
> Alex: First, could you confirm your employee ID? It's just to verify your account.
>
> Alex: Thanks! I've sent a reset link to the mobile number on your profile. Did a text come through?
>
> Alex: Great. Go ahead and pick a new password. No need to share it with me.
>
> Alex: Can you try signing in on your laptop and let me know how it goes?

## 账号被锁

### 按这个顺序问

- 🔊 What does the screen say?（E：屏幕上写的什么）
- 🔊 Can I see your badge real quick? It's just to verify your account.（核实身份，按公司规定）
- 🔊 Did you change your password recently?（C：最近改过密码吗）
- 🔊 When did it first lock you out?（O：第一次被锁是什么时候）
- 🔊 Does it lock again after it's unlocked, or was it just this once?（O：是反复被锁，还是只有这一次）
- 🔊 Do you have work email on any other devices, like your phone or a tablet?（P：还有哪些设备登着工作账号）
- 🔊 Has any of them been asking you for a password lately?（让用户描述他看到的）
- 🔊 Is it possible one of them still has your old password saved?（C：说成一种可能，免得用户觉得被追责）
- 🔊 Is anything urgent waiting on this?（I：有没有急事）
- 🔊 Could you update the password on your phone now, while you're here?（测试：当场更新手机上的密码）
- 🔊 Can you try signing in on your laptop now?（测试：再登录一次）

### 示范对话

#### 对话：一周被锁了三次（柜台）

> **User (Hannah):** Hi, I'm locked out again. Third time this week.
> **Agent:** Oh no, that's no fun. Can I see your badge real quick? It's just to verify your account.
> **User (Hannah):** Sure, here.
> **Agent:** Thanks, Hannah. What does the screen say?
> **User (Hannah):** "Your account has been locked. Contact your administrator."
> **Agent:** Got it. Did you change your password recently?
> **User (Hannah):** Yeah, last Monday. It made me change it.
> **Agent:** And since then, does it lock again after we unlock it, or is today the first time?
> **User (Hannah):** It keeps happening. It's fine for a day, and then boom, locked again.
> **Agent:** Okay. Do you have work email on any other devices, like your phone or a tablet?
> **User (Hannah):** My phone. And my old laptop at home, I think.
> **Agent:** Has either of them been asking you for a password lately?
> **User (Hannah):** Oh! My phone's been bugging me for days. I just keep hitting Cancel.
> **Agent:** That's probably it. When a device still has your old password saved, it keeps trying it in the background, and every try counts as a failed sign-in. I've unlocked your account. Could you update the password on your phone now, while you're here?
> **User (Hannah):** Sure… okay, it's syncing.
> **Agent:** Perfect. And when you get home, could you either sign out of work email on the old laptop, or update it there too?
> **User (Hannah):** Will do. Thanks so much!

点评：

- 在柜台上，可以按公司规定看工牌核实身份，同样补一句原因。
- "does it lock again after we unlock it, or is today the first time?" 用二选一问频率。偶尔输错一次和反复被锁，原因完全不同。
- Alex 没有问 "Did you type the wrong password too many times?"，而是问其他设备最近有没有在要密码，让用户描述他看到的。Hannah 自己就想起来了。
- 解释原因时说的是"设备在后台用旧密码反复尝试"，没有怪用户。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 请他出示工牌 | Badge, please? | Can I see your badge real quick? | Would you mind showing me your badge? It's just to verify your account. |
| 问是不是反复被锁 | Again? | Does it lock again after it's unlocked? | Has it locked again since the last time it was unlocked? |
| 问还有哪些设备登了工作邮箱 | Other devices? | Do you have work email on any other devices? | Is your work account set up on any other devices, like a phone or tablet? |
| 问是不是有设备还存着旧密码 | Old password saved? | Is it possible one of them still has your old password saved? | Could one of those devices still be using your old password? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "It keeps locking me out." | 老是把我锁住 | Does it happen right after you change your password, or randomly? |
| "My phone keeps bugging me for a password." | 手机老是弹窗要密码 | Have you updated the password on your phone since you changed it? |
| "I didn't do anything different." | 我什么都没改 | No problem. When did you last change your password? |
| "It says to contact my administrator." | 提示让我联系管理员 | Got it. That usually means the account's locked. When did it start? |

### 换成 Teams 或邮件

反复被锁的情况，解锁之后最好再发一封邮件，把需要用户检查的东西列出来，方便他回家后对照着查：

> Hi Hannah,
>
> I've unlocked your account. Since this has happened a few times this week, I'd like to find what's causing it. Could you let me know:
>
> 1. When did you last change your password?
> 2. Which devices have your work email set up, such as your phone, a tablet, or an older laptop?
> 3. Have any of them been asking you for a password lately?
>
> A device with an old saved password is the most common cause, so updating it there usually stops the lockouts.
>
> Thanks,
>
> Alex

## 换了新手机，收不到验证

### 按这个顺序问

- 🔊 Are you getting a notification on your phone, or nothing at all?（S：有通知，还是完全没反应）
- 🔊 Did you get a new phone recently?（C：最近换手机了吗）
- 🔊 Do you still have the old phone, or did you trade it in?（C：旧手机还在吗）
- 🔊 Did you install the Authenticator app on the new one?（P：新手机上装了吗）
- 🔊 When you open the app, do you see your Brightline account in it?（让用户描述他看到的）
- 🔊 For security, I'm going to call you back on the number in the company directory. Is that still your number?（核实身份，按公司规定）
- 🔊 Do you have your laptop in front of you?（准备操作）
- 🔊 Do you see a button that says "Add sign-in method"?（让用户描述他看到的）
- 🔊 What do you see on your laptop now?（测试）
- 🔊 Did the test notification come through on your phone?（测试）
- 🔊 Can you try signing in again?（确认解决）

### 示范对话

#### 对话：周末换了手机（Teams 语音，回拨核实）

> **User (Olivia):** Hi Alex, I got a new phone this weekend, and now I can't approve sign-ins. Outlook on the web keeps asking me to approve on my phone.
> **Agent:** Ah, that's a common one after a phone upgrade. Are you getting a notification on the new phone, or nothing at all?
> **User (Olivia):** Nothing at all.
> **Agent:** Okay. Do you still have the old phone, or did you trade it in?
> **User (Olivia):** I traded it in. It's gone.
> **Agent:** No problem. Did you install the Authenticator app on the new one?
> **User (Olivia):** I did, but it's empty. There's nothing in it.
> **Agent:** Got it, so the app's there, but your Brightline account isn't. Since I need to reset your sign-in method, I have to verify you first. For security, I'm going to hang up and call you back on the number in the company directory. Is that still your number?
> **User (Olivia):** Yep, I kept the same number.
> **Agent:** Great. Talk to you in a sec.
> **User (Olivia):** Hello?
> **Agent:** Hi Olivia, it's Alex again. Thanks for picking up. I've removed the old phone from your account. Do you have your laptop in front of you?
> **User (Olivia):** Yep.
> **Agent:** I just sent you a link in Teams. It opens your sign-in settings. Do you see a button that says "Add sign-in method"?
> **User (Olivia):** Yes.
> **Agent:** Click it and choose Authenticator app. What do you see on your laptop now?
> **User (Olivia):** A QR code.
> **Agent:** Perfect. Open Authenticator on your phone, tap the plus sign, choose Work or school account, and scan the QR code. And just so you know, you'll never need to share a code with me. You'll just tap Approve on your phone.
> **User (Olivia):** Okay, scanned. Now it's sending me a test.
> **Agent:** Go ahead and approve it. Did it go through?
> **User (Olivia):** It says "Notification approved."
> **Agent:** Awesome. Can you try signing in to Outlook on the web again?
> **User (Olivia):** It worked!

点评：

- "Do you still have the old phone, or did you trade it in?" 是这个场景里最关键的一问。旧手机还在，用户可以先用旧手机批准登录，再自己把新手机加上；旧手机没了，才需要 IT 重置验证方式。
- 重置验证方式风险比较高，Alex 按公司规定挂断后回拨到通讯录里的号码，确认是本人。挂断之前先说明原因："For security…"，用户就不会觉得奇怪。
- "So the app's there, but your Brightline account isn't." 是复述确认，把用户说的 "it's empty" 换成更准确的说法。
- Alex 主动说 "you'll never need to share a code with me"。这句话也是安全提醒：以后有人冒充 IT 来要验证码，用户就知道不对劲。第 24 章会讲这类安全事件。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是不是换了手机 | New phone? | Did you get a new phone recently? | Have you switched to a new phone recently? |
| 问旧手机还在不在 | Still have the old one? | Do you still have the old phone, or did you trade it in? | Do you still have access to your old phone, by any chance? |
| 问 App 里有没有公司账号 | Is your account there? | When you open Authenticator, do you see your Brightline account? | Could you open Authenticator and check whether your Brightline account is listed? |
| 说明要回拨核实 | I'll call you back. | For security, I'm going to call you back on the number in the directory. | For security, our policy is to call you back on the number in the company directory. Is that okay? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "It's not pinging my phone." | 手机上没有弹出通知 | Are you getting nothing at all, or a notification that disappears? |
| "The app's there, but it's blank." | App 装了，但里面是空的 | Did you move your accounts over from the old phone? |
| "I swapped phones over the weekend." | 周末换了手机 | Do you still have the old one, or did you trade it in? |
| "It wants me to type in a number." | 它让我输入一个数字 | Do you see a two-digit number on your laptop screen? |

最后一行说的是"数字匹配"：电脑屏幕上会显示一个两位数，用户把它输到手机上。你只需要确认他看到了这个数字，不需要、也不应该让他把数字念给你：这个数字是用来输进手机的，不是用来告诉别人的。

### 换成 Teams 或邮件

如果用户是发邮件来的，先回一封邮件，说明需要回拨核实，再约个时间：

> Hi Olivia,
>
> I can help you set up Authenticator on your new phone. Because this changes how you sign in, I'll need to verify your identity with a quick call to the number listed in the company directory.
>
> Could you let me know a good time to call today?
>
> One more thing: please don't send me any codes from the app. IT will never ask for them.
>
> Thanks,
>
> Alex

## 打不开共享文件夹或 SharePoint 网站

### 按这个顺序问

- 🔊 Which folder or site are you trying to open?（S：哪个文件夹或网站）
- 🔊 Could you paste the link here?（E：把链接发过来）
- 🔊 What happens when you click it? Does it say you need permission, or does it not load at all?（E：是提示没权限，还是根本打不开）
- 🔊 Were you able to open it before, or is this your first time?（C：以前能打开吗）
- 🔊 Do your teammates have access to it?（P：同事能打开吗）
- 🔊 Do you need to edit the files, or just view them?（要什么权限）
- 🔊 Do you know who owns the site, or who usually approves access?（谁来批准）
- 🔊 Have you clicked "Request access" already?（T：已经申请过吗）
- 🔊 Is there a deadline on this?（I：有多急）
- 🔊 So just to confirm, you need edit access to the Marketing site, and Jen can approve it, right?（复述确认）

### 示范对话

#### 对话：调到新部门，打不开团队网站（Teams 聊天）

> **User (Carlos):** hey, I can't get into the campaign folder on SharePoint
> **Agent:** Hi Carlos! Happy to help. Could you paste the link here?
> **User (Carlos):** brightline.sharepoint.com/sites/Marketing
> **Agent:** Thanks. What happens when you click it? Does it say you need permission, or does it not load at all?
> **User (Carlos):** it says "You need permission to access this item"
> **Agent:** Got it. Were you able to open it before, or is this your first time?
> **User (Carlos):** first time, I just moved to the marketing team
> **Agent:** Ah, welcome to the team! Do you need to edit the files, or just view them?
> **User (Carlos):** edit, I'm supposed to update the budget sheet
> **Agent:** Okay. Do you know who owns the site, or who usually approves access?
> **User (Carlos):** probably Jen Morales, she's my manager
> **Agent:** Perfect. Is there a deadline on this?
> **User (Carlos):** kinda, the budget's due Friday
> **Agent:** Understood. So just to confirm, you need edit access to the Marketing site, and Jen can approve it, right?
> **User (Carlos):** yep
> **Agent:** Great. I'm sending the request to Jen now. Once she approves, it usually starts working within 15 minutes. Your ticket number is INC0012388.

点评：

- 聊天里每条消息只问一件事，用户回一个短句就行（第 16 章）。
- "Does it say you need permission, or does it not load at all?" 把权限问题和网络问题分开。提示没权限，就不用再去查网络。
- "Do you need to edit the files, or just view them?" 问清楚要什么权限，只开需要的那一级。
- 开权限要按公司流程走，通常要网站的负责人或用户的经理批准。Alex 问的是 "who usually approves access?"，没有自己直接把权限开了。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 请他发链接 | Link? | Could you paste the link here? | Could you send me the link to the folder you're trying to open? |
| 问是要编辑还是只看 | Edit or view? | Do you need to edit the files, or just view them? | Will you need to edit the files, or is view access enough? |
| 问谁负责批准 | Who approves? | Who usually approves access to it? | Do you know who owns the site, or who usually approves access? |
| 问以前能不能打开 | Before? | Were you able to open it before? | Have you had access to this folder in the past? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "It's asking me to request access." | 页面让我申请权限 | Have you clicked "Request access" already? |
| "It just spins." | 一直在转圈加载 | Do other SharePoint sites load for you? |
| "My coworker can get in." | 同事能进去 | Is your coworker on the same team, or a different one? |
| "I had access last week." | 上周还能进 | Did anything change, like moving teams or a new role? |

### 换成 Teams 或邮件

权限申请经常通过工单进来，信息不全时，回一封邮件一次问齐：

> Hi Carlos,
>
> Thanks for your request. To set up access to the right place, could you reply with:
>
> 1. The link to the folder or site
> 2. Whether you need to edit files or just view them
> 3. Who owns the site or usually approves access (often your manager)
>
> Once the owner approves, access usually starts working within 15 minutes.
>
> Thanks,
>
> Alex

## 练一练

**练习 1：排顺序。** 下面是"账号被锁"场景里的问题，顺序打乱了。按本章的顺序排好，再从头到尾说一遍。

- Is it possible one of them still has your old password saved?
- What does the screen say?
- Do you have work email on any other devices?
- Can I see your badge real quick? It's just to verify your account.
- Did you change your password recently?
- Does it lock again after it's unlocked, or was it just this once?

<details markdown="1"><summary>看答案</summary>

1. What does the screen say?
2. Can I see your badge real quick? It's just to verify your account.
3. Did you change your password recently?
4. Does it lock again after it's unlocked, or was it just this once?
5. Do you have work email on any other devices?
6. Is it possible one of them still has your old password saved?

第 1、2 句的顺序可以对调：先核实身份，再问屏幕上写的什么，也完全没问题。

</details>

**练习 2：改成安全的说法。** 下面几句话都有安全问题，改一改。

1. What's your password? I'll test it for you.
2. Read me the code from your phone.
3. I'll set your password to Welcome123, and you can use that.
4. Since you're in a hurry, I'll skip the verification.

<details markdown="1"><summary>参考说法</summary>

1. You don't need to share your password with me. Let's reset it from the self-service page, so only you know the new one.
2. Please don't share any codes with me. When the notification shows up, just tap Approve.
3. I'm sending a reset link to the mobile number on your profile, so you can pick a new one yourself.
4. I know you're in a hurry. It'll just take a second. Could I get your employee ID?

</details>

**练习 3：别问得像在追责。** 下面几句话会让用户不舒服，换个说法。

1. You typed the wrong password too many times, right?
2. Why didn't you set up the new phone before you traded in the old one?
3. You don't have permission for that folder.

<details markdown="1"><summary>参考说法</summary>

1. It looks like there were a few failed sign-ins. Do you have work email on any other devices?
2. No problem, that happens a lot. Did you install Authenticator on the new phone?
3. It looks like your account isn't on that site yet. Do you know who usually approves access?

</details>

**练习 4：说成二选一。**

1. 问他提示的是"密码过期"还是"密码不对"
2. 问他是要编辑文件，还是只看
3. 问他旧手机还在，还是已经换掉了
4. 问他是反复被锁，还是只有这一次

<details markdown="1"><summary>看答案</summary>

1. Does it say your password has expired, or that it's incorrect?
2. Do you need to edit the files, or just view them?
3. Do you still have the old phone, or did you trade it in?
4. Does it lock again after it's unlocked, or was it just this once?

</details>

## 上班试试

把你们公司核实身份的规定，用英语写成两三句话，比如 "Could I get your employee ID? And can you confirm your manager's name?"，贴在显示器旁边。今天每通账号类的电话都照着说，结束前再加一句安全提醒："Just so you know, IT will never ask for your password or a code."

## 记忆卡片

| 中文意思 | English | 对方可能的回答 |
|---|---|---|
| 登录的时候是什么情况？ | What happens when you try to sign in? | It says my password expired. |
| 修之前，能告诉我您的员工号吗？只是核实一下账号。 | Before we fix it, could I get your employee ID? It's just to verify your account. | Sure, it's 30-77-15. |
| 提示是密码过期，还是密码不对？ | Does it say your password has expired, or that it's incorrect? | It says expired. |
| 您还记得大概什么时候改的密码吗？ | Do you remember roughly when you last changed it? | Maybe three months ago? |
| 试过自助重置页面吗？ | Have you tried the self-service reset page? | No, I didn't know there was one. |
| 新密码不用告诉我。 | You don't need to share it with me. | Oh, okay. Good to know. |
| 我很快看一下您的工牌，可以吗？只是核实一下。 | Can I see your badge real quick? It's just to verify your account. | Sure, here you go. |
| 解锁以后还会再被锁，还是只有这一次？ | Does it lock again after it's unlocked, or was it just this once? | It keeps happening. |
| 您在别的设备上也登了工作邮箱吗，比如手机或平板？ | Do you have work email on any other devices, like your phone or a tablet? | Just my phone. |
| 最近有哪台设备一直在要密码吗？ | Has any of them been asking you for a password lately? | My phone has, actually. |
| 旧手机还在，还是已经换掉了？ | Do you still have the old phone, or did you trade it in? | I traded it in. |
| 打开 App，能看到公司的账号吗？ | When you open the app, do you see your Brightline account in it? | No, it's empty. |
| 为了安全，我回拨到通讯录里的号码。这个号码还是您的吗？ | For security, I'm going to call you back on the number in the company directory. Is that still your number? | Yep, same number. |
| 您永远不需要把验证码告诉我。 | You'll never need to share a code with me. | Got it. |
| 您想打开的是哪个文件夹或网站？ | Which folder or site are you trying to open? | The Marketing site on SharePoint. |
| 提示是需要权限，还是根本打不开？ | Does it say you need permission, or does it not load at all? | It says I need permission. |
| 您是要编辑文件，还是只看？ | Do you need to edit the files, or just view them? | I need to edit them. |
| 您知道这个网站是谁负责，或者一般谁批准权限吗？ | Do you know who owns the site, or who usually approves access? | Probably my manager, Jen. |

## 小结

账号类的问题，第一步永远是按公司规定核实身份，问的时候补一句原因。接着用二选一把情况分开：过期还是输错，偶尔被锁还是反复被锁，旧手机在还是不在，要编辑还是只看。从头到尾不问密码、不问验证码，还要主动告诉用户不用说。用户哪里做得不对，就把原因说成设备或系统的事，别问得像在追责。
