# 第 21 章　邮件、日历和 Teams

Outlook 和 Teams 是大家一上班就打开、一直开到下班的软件。它们一出问题，用户马上就没法干活，打电话来时往往很急。

好在这类问题有个很方便的地方：同一个账号，在电脑上的客户端、网页版和手机上都能用。"网页版能不能发？""手机上收不收得到？""测试通话里听不听得到自己？"一问就能知道，问题出在软件、电脑，还是账号本身。这一章的三个场景都会用到这个办法。

## Outlook 发不出邮件，或者收不到新邮件

### 按这个顺序问

- 🔊 Is it sending or receiving that's the problem?（S：是发不出，还是收不到）
- 🔊 Are your emails sitting in the Outbox, or bouncing back?（S：卡在发件箱，还是被退回）
- 🔊 Is it every email, or just the ones with attachments?（P：所有邮件，还是带附件的）
- 🔊 When did it start?（O：什么时候开始的）
- 🔊 Can you look at the very bottom of the Outlook window? What does it say?（让用户描述他看到的）
- 🔊 Is there any error message?（E：有没有报错）
- 🔊 Can you send from Outlook on the web, or on your phone?（排除法：换个地方发）
- 🔊 Has anything changed, like an update or a new add-in?（C：有什么变化）
- 🔊 Have you tried closing Outlook completely and opening it again?（T：试过什么）
- 🔊 Is anything urgent stuck in there?（I：有没有急着发的）

### 示范对话

#### 对话：邮件都卡在发件箱里（电话）

> **Agent:** IT Service Desk, this is Alex. How can I help?
> **User (Jason):** Hi, my emails aren't going out. They're just sitting there.
> **Agent:** Okay, let's figure it out. Are they sitting in your Outbox, or do they bounce back with an error?
> **User (Jason):** The Outbox. There are like six of them.
> **Agent:** Got it. Are you getting new emails, or has that stopped too?
> **User (Jason):** Now that you mention it, it's been really quiet all morning.
> **Agent:** Okay. Can you look at the very bottom of the Outlook window? Is there anything written there, like "Disconnected" or "Working Offline"?
> **User (Jason):** Um… yeah. It says "Working Offline."
> **Agent:** That's it. Outlook got switched to offline mode. That button's really easy to hit by accident. Can you click the Send/Receive tab at the top?
> **User (Jason):** Okay.
> **Agent:** Do you see a button called "Work Offline"? If it's on, it looks shaded, like it's pressed in.
> **User (Jason):** Yeah, it's shaded gray.
> **Agent:** Click it once for me. What happens to the Outbox?
> **User (Jason):** Oh! They're going out. The Outbox is empty.
> **Agent:** Perfect. And are new emails coming in now?
> **User (Jason):** Yep, a bunch just showed up.
> **Agent:** Great. Anything urgent in there you want to double-check went out?
> **User (Jason):** I'll check the contract one, but I think we're good. Thanks!

点评：

- 第一问就用二选一，把"卡在发件箱"和"被退回"分开。前者多半是这台电脑的 Outlook 连不上，后者往往是收件地址或邮件本身有问题，查的方向完全不同。
- "Are you getting new emails, or has that stopped too?" 用户只说了发不出，Alex 顺便问了收件。收发都停了，说明 Outlook 整个断开了。
- "Can you look at the very bottom of the Outlook window?" 让用户描述他看到的。用户不一定知道"脱机"是什么意思，但能把屏幕上的字念出来。
- 原因说成 "That button's really easy to hit by accident"，用户就不会觉得是在怪他。
- "Work Offline" 按钮只在经典版 Outlook 里有，新版 Outlook 没有。碰到类似的问题，可以先问一句 "Are you on the classic Outlook or the new one?"。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是发不出还是收不到 | Sending or receiving? | Is it sending or receiving that's the problem? | Could you tell me whether the issue is with sending, receiving, or both? |
| 问邮件是卡住还是被退回 | Outbox? | Are they sitting in your Outbox, or bouncing back? | Are the messages staying in your Outbox, or are you getting a bounce-back? |
| 请他看窗口底部 | Look at the bottom? | Can you look at the very bottom of the Outlook window? | Could you check the bar at the bottom of the Outlook window for me? |
| 问网页版能不能发 | Web okay? | Can you send from Outlook on the web? | Would you mind trying to send the same email from Outlook on the web? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "My emails are stuck." | 邮件卡住了 | Are they in your Outbox, or in Drafts? |
| "I got a bounce-back." | 收到了退信 | Could you forward the bounce-back message to me? |
| "Outlook's not updating." | Outlook 不刷新了 | When did the last new email come in? |
| "It says I'm over my limit." | 提示我超出了限额 | Does it mention your mailbox size, or the attachment size? |

### 换成 Teams 或邮件

用户发不出邮件时，自然会在 Teams 上找你：

> Alex: Hi Jason, I saw your message. Are your emails stuck in the Outbox, or bouncing back?
>
> Alex: Got it. Could you look at the very bottom of the Outlook window and tell me what it says?
>
> Alex: Thanks. That means Outlook is in offline mode. On the Send/Receive tab, click "Work Offline" once to turn it off.
>
> Alex: Did the Outbox clear?

## 共享邮箱和日历权限

### 按这个顺序问

- 🔊 Which mailbox or calendar do you need?（S：哪个邮箱或日历）
- 🔊 Is it a shared mailbox, like a team inbox, or a person's calendar?（S：是共享邮箱，还是某个人的日历）
- 🔊 What do you need to do with it? Read it, send from it, or manage meetings?（要什么权限）
- 🔊 Should you be able to see private meetings, or just the regular ones?（权限的细节）
- 🔊 Did you have access to it before?（C：以前有过权限吗）
- 🔊 Does anyone else on your team already have access?（P：同事有没有权限）
- 🔊 Who can approve this?（谁来批准）
- 🔊 When do you need it by?（I：什么时候要）
- 🔊 So just to confirm, you need to manage Ms. Garcia's calendar, without private items, right?（复述确认）
- 🔊 Is it okay if I add it to your Outlook once it's approved?（许可）

### 示范对话

#### 对话：新来的助理要管领导的日历（柜台）

> **User (Linda):** Hi! I'm the new assistant for Ms. Garcia, and I need to manage her calendar.
> **Agent:** Welcome! Happy to help with that. Just so I set up the right thing, do you need to manage her calendar only, or her email too?
> **User (Linda):** Mostly the calendar. Accepting meetings, booking rooms, that kind of thing.
> **Agent:** Got it. Should you be able to see the details of her private meetings, or just the regular ones?
> **User (Linda):** Hmm, good question. I'm not sure. Probably just the regular ones.
> **Agent:** No problem, that's something Ms. Garcia can decide. Since it's her calendar, we'll need her approval. Is she in the office today?
> **User (Linda):** She's traveling until Thursday.
> **Agent:** Okay. Could she reply to an email from me, or is there someone else who approves this for her?
> **User (Linda):** She checks email on her phone. She'll reply.
> **Agent:** Perfect. And when do you need it by?
> **User (Linda):** She asked me to set up meetings for next week, so ideally today.
> **Agent:** Understood. So just to confirm, you need to manage Ms. Garcia's calendar, without private items, and she'll approve by email, right?
> **User (Linda):** That's right.
> **Agent:** Great. I'll email her now and copy you. Once she says yes, her calendar should show up in your Outlook within an hour or so.

点评：

- 先问清楚要什么：只管日历，还是邮件也要管。权限只开需要的那一部分。
- "Should you be able to see the details of her private meetings…?" 这种问题，用户自己可能根本没想过。Alex 没有替她做决定，而是交给日历的主人来定。
- 别人的邮箱和日历，要本人或负责人批准。"Could she reply to an email from me, or is there someone else who approves this for her?" 是委婉问加二选一，给了对方两条路。
- 结尾的复述把三件事一次说清：管谁的日历、权限范围、谁来批准。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是只要日历还是邮件也要 | Calendar or email? | Do you need her calendar only, or her email too? | Will you need access to her calendar only, or her inbox as well? |
| 问要做什么操作 | What do you need to do? | What do you need to do with it? Read it, or send from it? | Could you tell me what you'll need to do, such as reading, sending, or managing meetings? |
| 问谁来批准 | Who approves? | Who can approve this? | Do you know who would need to approve this access? |
| 问什么时候要 | When? | When do you need it by? | Is there a date you need this set up by? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "I need to get into the team inbox." | 我要进团队的共享邮箱 | Which address is it? |
| "My boss wants me to handle her calendar." | 领导让我帮她管日历 | Got it. Does she want you to accept meetings for her too? |
| "I can see it, but I can't send from it." | 能看到，但发不了 | What happens when you try to send from it? |
| "It was there before I got my new laptop." | 换新电脑之前还有 | Did it show up in Outlook by itself, or did someone add it for you? |

### 换成 Teams 或邮件

这个场景的邮件，是写给日历的主人请她批准的。把要开的权限写具体，对方一眼就能决定：

> Hi Ms. Garcia,
>
> Linda Chen has asked for access to manage your calendar, including accepting meetings and booking rooms. She won't be able to see your private meetings unless you'd like her to.
>
> Could you reply to confirm you approve this access? If you'd also like her to see private meetings, just let me know.
>
> Thanks,
>
> Alex
>
> IT Service Desk

## Teams 会议：听不到、看不见、共享不了

### 按这个顺序问

- 🔊 Is it audio, video, or screen sharing?（S：是声音、视频，还是共享屏幕）
- 🔊 Can you hear them, or is it just that they can't hear you?（S：谁听不到谁）
- 🔊 Is the microphone icon at the top of the meeting crossed out?（让用户描述他看到的：先排除静音）
- 🔊 Are you using a headset, or the laptop's built-in mic?（P：用的什么设备）
- 🔊 Did you plug in anything new recently, like a headset or a dock?（C：最近换了什么设备）
- 🔊 What does it say under Microphone in your device settings?（让用户描述他看到的）
- 🔊 Is it every meeting, or just this one?（O：每次都这样吗）
- 🔊 Does your mic work in a test call?（排除法：用测试通话试一下）
- 🔊 Have you tried leaving the meeting and joining again?（T：试过什么）
- 🔊 When does your meeting start?（I：有多急）

### 示范对话

#### 对话：开会时别人听不到我（电话，用户正在开 Teams 会）

> **User (Grace):** Alex, help! I'm in a meeting, and nobody can hear me.
> **Agent:** Okay, let's get you sorted fast. Can you hear them, or is it just that they can't hear you?
> **User (Grace):** I can hear them fine. They just can't hear me.
> **Agent:** Got it. Is the microphone icon at the top of the meeting crossed out?
> **User (Grace):** No, it's not crossed out.
> **Agent:** Okay. Are you using a headset, or the laptop's built-in mic?
> **User (Grace):** A headset. I just got a new one yesterday.
> **Agent:** That might be it. Can you click the three dots at the top of the meeting, then Settings, then Devices? What does it say under Microphone?
> **User (Grace):** It says… "Jabra Speak." That's my old speakerphone.
> **Agent:** There we go. Can you click that and pick your new headset from the list?
> **User (Grace):** Okay, done. Hello? … They say they can hear me now!
> **Agent:** Perfect. Go enjoy your meeting. If it happens again, just send me a message.

点评：

- 用户正在开会，非常着急。Alex 的第一句就是二选一，几秒钟之内就缩小到"对方听不到我"这一种情况。
- 先排除最简单的原因：Teams 里是不是静音了。问的是 "Is the microphone icon… crossed out?"，用户看一眼就能回答。
- "What does it say under Microphone?" 请用户念出屏幕上的字，比问 "Is the right device selected?" 可靠得多。用户觉得"选对了"，不代表真的选对了。
- 新耳机就是"最近的变化"（C），这种问题十有八九和它有关。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是哪方面的问题 | Audio or video? | Is it audio, video, or screen sharing? | Could you tell me whether the issue is with audio, video, or screen sharing? |
| 问是谁听不到谁 | Who can't hear? | Can you hear them, or is it just that they can't hear you? | Are you able to hear the others, or is it only that they can't hear you? |
| 问用的是什么麦克风 | Headset? | Are you using a headset, or the laptop's built-in mic? | Which microphone are you using at the moment, a headset or the built-in one? |
| 请他念出设置里的麦克风 | Which mic? | What does it say under Microphone? | Could you tell me which device is listed under Microphone in your settings? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "They can't hear me." | 他们听不到我 | Can you hear them okay? |
| "I sound like a robot." | 我的声音断断续续的，像机器人 | Are you on Wi-Fi? Does it get better if you turn off your video? |
| "My screen share is just black." | 共享出去是黑屏 | Are you sharing your whole screen, or just one window? |
| "The share button's grayed out." | 共享按钮是灰的 | Are you the organizer, or a guest in someone else's meeting? |

### 换成 Teams 或邮件

用户正在开会、没法打电话时，会在 Teams 里打字找你。问题要短，步骤要一条一条给：

> Alex: Hi Grace, I can help. Can you hear the others, or is it just that they can't hear you?
>
> Alex: Got it. In the meeting window, click the three dots at the top, then Settings, then Devices. What does it say under Microphone?
>
> Alex: That's your old speakerphone. Click it and choose your new headset.
>
> Alex: Can they hear you now?

## 练一练

**练习 1：用排除法。** 每种情况，用一个问题排除一大片可能。

1. Outlook 收不到新邮件
2. Teams 会议里别人听不到你
3. 用户看不到同事共享给他的日历

<details markdown="1"><summary>参考说法</summary>

1. Do new emails show up in Outlook on the web?（网页版能收到，问题就在这台电脑的 Outlook 上）
2. Does your mic work in a test call?
3. Can you see the calendar in Outlook on the web?

</details>

**练习 2：说成二选一或三选一。** 用户说得很笼统，用选择题问清楚。

1. "My email's broken."
2. "Teams is acting up."
3. "I can't get into the team inbox."

<details markdown="1"><summary>参考说法</summary>

1. Is it sending or receiving that's the problem?
2. Is it audio, video, or screen sharing?
3. Is the inbox missing from Outlook altogether, or can you see it but not send from it?

</details>

**练习 3：复述确认。** 用户 Linda 要管领导 Ms. Garcia 的日历，不看私人会议，Ms. Garcia 会通过邮件批准。用一句话复述，请她确认。

<details markdown="1"><summary>参考说法</summary>

So just to confirm, you need to manage Ms. Garcia's calendar, without private items, and she'll approve by email, right?

</details>

**练习 4：让用户念出屏幕上的字。** 下面的问题都在让用户下判断，改成让他描述看到的东西。

1. Is Outlook offline?
2. Is the right microphone selected?
3. Are you muted?

<details markdown="1"><summary>参考说法</summary>

1. Can you look at the very bottom of the Outlook window? What does it say?
2. What does it say under Microphone in your device settings?
3. Is the microphone icon at the top of the meeting crossed out?

</details>

## 上班试试

今天碰到 Outlook 或 Teams 的问题，至少用一次排除法：网页版、手机、测试通话，任选一个。下班前回想一下，这个问题帮你省掉了多少排查的步骤。

## 记忆卡片

| 中文意思 | English | 对方可能的回答 |
|---|---|---|
| 是发不出，还是收不到？ | Is it sending or receiving that's the problem? | Sending. They're stuck. |
| 邮件是卡在发件箱里，还是被退回了？ | Are your emails sitting in the Outbox, or bouncing back? | They're in the Outbox. |
| 新邮件还能收到吗，还是也停了？ | Are you getting new emails, or has that stopped too? | Actually, it's been quiet all morning. |
| 能看一下 Outlook 窗口最下面写的什么吗？ | Can you look at the very bottom of the Outlook window? What does it say? | It says "Working Offline." |
| 用网页版的 Outlook 能发出去吗？ | Can you send from Outlook on the web? | Yeah, the web version works. |
| 是所有邮件，还是只有带附件的？ | Is it every email, or just the ones with attachments? | Just the ones with big attachments. |
| 您需要哪个邮箱或日历？ | Which mailbox or calendar do you need? | My manager's calendar. |
| 只要她的日历，还是邮件也要？ | Do you need her calendar only, or her email too? | Just the calendar. |
| 您需要能看到私人会议的内容吗，还是只看普通会议？ | Should you be able to see private meetings, or just the regular ones? | Just the regular ones, I think. |
| 这个谁能批准？ | Who can approve this? | My manager can. |
| 您什么时候要用？ | When do you need it by? | Ideally today. |
| 是声音、视频，还是共享屏幕的问题？ | Is it audio, video, or screen sharing? | Audio. Nobody can hear me. |
| 您能听到他们，只是他们听不到您吗？ | Can you hear them, or is it just that they can't hear you? | I can hear them fine. |
| 会议上方的麦克风图标有没有被划掉？ | Is the microphone icon at the top of the meeting crossed out? | No, it's not. |
| 您用的是耳机，还是电脑自带的麦克风？ | Are you using a headset, or the laptop's built-in mic? | A new headset. |
| 设备设置里"麦克风"下面写的是什么？ | What does it say under Microphone in your device settings? | It says "Jabra Speak." |
| 在测试通话里麦克风能用吗？ | Does your mic work in a test call? | Yeah, I can hear myself. |

## 小结

邮件和 Teams 的问题，先用选择题把情况分开：发不出还是收不到，卡在发件箱还是被退回，声音、视频还是共享屏幕。再用排除法问一句，网页版、手机、测试通话都可以，问题出在哪一层马上就清楚了。请用户念出屏幕上的字，比让他判断"是不是脱机了""是不是选对了"可靠得多。共享邮箱和日历的权限，要问清楚具体要做什么，再请主人或负责人批准。
