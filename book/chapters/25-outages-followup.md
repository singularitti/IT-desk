# 第 25 章　大面积故障与工单跟进

前面几章的场景，基本都是一个人、一个问题。这一章讲几种不太一样的情况。

一类是很多人同时出问题。十分钟里接到三个说 Teams 打不开的电话，三台电脑同时坏掉的可能性很小，多半是某个服务出了故障。发现得越早，越少走弯路。发现的办法，就是第 13 章 SCOPE IT 里的 P：问范围。

另一类是一张工单的后半程：用户不回复了怎么跟进，回电时间怎么约，关单之前怎么确认。最后再讲一讲怎么服务时间特别紧的高管。这些场合，问题本身都不难，难的是问得让对方好回答、愿意回答。

## 好几个人同时出问题

### 按这个顺序问

接到电话，先照常问。一旦听出"不止我一个人"，就要换个思路：别再一项项地查这台电脑，赶紧弄清楚影响范围有多大。

- 🔊 Is anyone else around you having the same problem?（P：范围，最关键的一问）
- 🔊 Is it just Teams, or other apps too?（P：哪些应用）
- 🔊 Which office are you in, or are you working remotely?（P：在哪儿）
- 🔊 Roughly what time did it stop working?（O：几点开始的）
- 🔊 Does it work in the browser, or is it the same there?（排除法）
- 🔊 What does the error say, exactly?（E：报错原文）
- 🔊 Is this stopping you from working, or can you get by for now?（I：影响）
- 🔊 Is there a meeting or deadline coming up that this affects?（I：有没有急事）
- 🔊 What's the best way to reach you when it's back up?（恢复以后怎么通知他）

确定是大面积故障以后，后面打来的电话就不用每个都从头排查了。记下对方的名字、地点和影响，告诉他已知的情况和下一次更新的时间，再帮他想个临时办法。比如这样说："We're aware of an issue with Teams in the Denver office, and our team is working on it." "We'll send an update by ten." "In the meantime, you can join meetings by phone."

### 示范对话

#### 对话：十分钟内第三个电话（电话）

> **User (Grace):** Hey, Teams isn't loading for me. It just spins.
> **Agent:** Okay, sorry about that. Is anyone else around you having the same problem?
> **User (Grace):** Let me ask… yeah, the whole row, actually.
> **Agent:** Got it, that's really helpful. Which office are you in?
> **User (Grace):** Denver, fourth floor.
> **Agent:** And roughly what time did it stop working?
> **User (Grace):** Right around nine, I think.
> **Agent:** Okay. Is it just Teams, or Outlook too?
> **User (Grace):** Outlook's fine. Just Teams.
> **Agent:** Does Teams work in the browser, at teams.microsoft.com?
> **User (Grace):** Hang on… nope, same thing.
> **Agent:** Okay, thanks. You're actually the third call about this in the last ten minutes, so it looks like a wider issue, not your laptop. I'm flagging it to our Microsoft 365 team right now. Is this stopping you from working, or can you get by for now?
> **User (Grace):** I have a call with a client at ten.
> **Agent:** Got it. If Teams isn't back by then, can you join by phone? The dial-in number's in the meeting invite.
> **User (Grace):** Yeah, I can do that.
> **Agent:** Great. I'll add you to the incident, so you'll get an email as soon as it's fixed.

点评：

- "Is anyone else around you having the same problem?" 是这通电话里最关键的问题。好几个人同时出问题，多半不是某一台电脑的事。
- "Does Teams work in the browser…?" 是一个排除法的问题。网页版也打不开，说明不是 Grace 电脑上的 Teams 坏了。
- 一旦确定是大面积故障，Alex 就不再逐项排查，只记下地点、时间和影响，并告诉 Grace 接下来会怎样。
- "Is this stopping you from working, or can you get by for now?" 问出了十点有个客户电话，Alex 就帮她想了个临时办法：用电话拨入会议。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问别人有没有同样的问题 | Anyone else? | Is anyone else around you having the same problem? | Could you check if anyone near you is seeing the same thing? |
| 问几点开始的 | When did it stop? | Roughly what time did it stop working? | Do you remember roughly when it stopped working? |
| 问网页版能不能用 | Does the browser work? | Does it work in the browser? | Could you try the web version and let me know if it's the same? |
| 问影响大不大 | Can you work? | Is this stopping you from working, or can you get by for now? | How much is this affecting your work at the moment? |
| 问恢复以后怎么通知他 | How should I reach you? | What's the best way to reach you when it's back up? | How would you like us to let you know once it's resolved? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "Is it just me?" | 是只有我这样吗 | Not sure yet. Is anyone else around you having trouble? |
| "The whole floor is down." | 整层楼都用不了了 | Thanks. Is it everything, or just certain apps? |
| "When will it be fixed?" | 什么时候能修好 | We don't have an ETA yet, but I'll update you within the hour. Is there anything urgent I can help you work around in the meantime? |
| "This is the third time this month." | 这个月都第三次了 | I hear you, that's frustrating. Is there a meeting or deadline it's affecting today? |
| "I already restarted twice." | 我已经重启两次了 | Thanks for trying that. Is it just Teams, or other apps too? |

"When will it be fixed?" 这个问题，没把握时千万别随口给一个时间。说 "We don't have a time yet."，再告诉对方什么时候会有下一次更新。

### 换成 Teams 或邮件

故障期间，可以给受影响的人发一封通知。除了说明情况，还可以顺便问一个问题，帮你们缩小范围。问完再说一句为什么要问：

> **Subject:** Teams not loading in the Denver office
>
> Hi everyone,
>
> We're aware that Teams isn't loading for some people in the Denver office, starting around 9:00 a.m. Our network team is working on it. If you have a meeting in the meantime, you can join by phone using the dial-in number in the invite.
>
> Is Teams working for you in the browser, or is it the same there? Just reply and let us know. It helps us narrow things down.
>
> We'll send another update by 10:00.
>
> Thanks,
> IT Service Desk

## 用户不回复，怎么跟进

### 按这个顺序问

工单发出去两三天没有回音，很常见。用户多半不是故意不理你，只是忙忘了。跟进的问题要短，最好让对方一句话就能答上来，比如"还有问题吗，还是已经好了？"

- 🔊 Hi Carlos, just checking in on your VPN ticket. Do you have a minute?（跟进的开场）
- 🔊 Were you able to try the steps I sent?（T：试了没有）
- 🔊 Did that fix it, or is it still the same?（结果，用二选一问）
- 🔊 Has it happened at all since then?（O：之后还出现过吗）
- 🔊 So it's better, but not completely fixed, right?（句尾问，把含糊的情况说清楚）
- 🔊 Is now a good time, or should I check back later?（方不方便）
- 🔊 Would a quick call be easier than going back and forth by email?（换个渠道）
- 🔊 What time works best for you today?（约时间）

### 示范对话

#### 对话：跟进一张没有回复的工单（Teams 语音）

> **Agent:** Hi Carlos, it's Alex from IT. Just checking in on your VPN ticket from Tuesday. Do you have a minute?
> **User (Carlos):** Oh, hey. Sorry, I saw your email and totally forgot to reply.
> **Agent:** No worries at all. Were you able to try the steps I sent?
> **User (Carlos):** I did the first one, the reinstall. It seemed better yesterday.
> **Agent:** Okay, good. Has it dropped at all since then?
> **User (Carlos):** Once, this morning. But it reconnected by itself.
> **Agent:** Got it. So it's better, but not completely fixed, right?
> **User (Carlos):** Yeah, pretty much.
> **Agent:** Okay. Would it be okay if I connected remotely sometime today to check the logs? It'll only take about ten minutes.
> **User (Carlos):** Sure. Today's pretty busy, though.
> **Agent:** What time works best for you?
> **User (Carlos):** Maybe after three?
> **Agent:** How about three-thirty?
> **User (Carlos):** Perfect.
> **Agent:** Great, I'll send you a Teams invite for three-thirty.

点评：

- Carlos 道歉说忘了回复，Alex 一句 "No worries at all" 就过去了，没有提"我发过两封邮件"。跟进是为了把问题解决，不是为了让对方难堪。
- "So it's better, but not completely fixed, right?" 用句尾问把一个含糊的回答说清楚。好了一半，工单就还不能关。
- 约时间时，先问对方 "What time works best for you?"，对方给了个大概（"after three"），Alex 再给一个具体的时间请他确认。这样来回的次数最少。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问问题还在不在 | Still happening? | Is it still happening? | Could you let me know if you're still seeing the issue? |
| 问试了没有 | Did you try it? | Were you able to try the steps I sent? | Have you had a chance to try the steps I sent over? |
| 问方不方便 | Good time? | Is now a good time, or should I check back later? | Is now a good time to talk, or would later today work better? |
| 约时间 | When are you free? | What time works best for you today? | When would be a good time for a quick call? |
| 问能不能关单 | Can I close it? | Is it okay if I close the ticket? | If everything's working, would it be okay if I closed the ticket? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "Sorry, I totally forgot to reply." | 不好意思，我完全忘了回复 | No worries at all. Is it still happening? |
| "It's kind of better?" | 好像好一点了 | Okay. Has it happened at all since yesterday? |
| "I haven't had time to try it." | 我还没来得及试 | Totally understand. Would it help if I walked you through it now? It'll take about five minutes. |
| "Can you call me next week?" | 下周再打给我行吗 | Sure. Which day works best for you? |
| "Oh, that fixed itself." | 哦，它自己好了 | Great. Is it okay if I close the ticket? You can always reply to reopen it. |

### 换成 Teams 或邮件

跟进可以分两步。第一次在 Teams 里发一句简短的：

> Alex: Hi Carlos, just checking in on your VPN ticket. Were you able to try the steps I sent? No rush, just let me know if it's still happening.

过两天还没有回复，再发一封邮件，说清楚什么时候关单，并告诉对方怎么重新打开：

> **Subject:** INC0012345 – VPN disconnecting – still happening?
>
> Hi Carlos,
>
> Just following up on your ticket about the VPN disconnecting. Is it still happening, or is it working now?
>
> If I don't hear back by Friday, I'll go ahead and close the ticket. You can reopen it anytime by replying to this email.
>
> Thanks,
> Alex

## 约回电时间

### 按这个顺序问

有时候问题当场解决不了，要查一查再回电；有时候用户正忙，要另约时间。约回电要确认的就是这几样：什么时间、用什么方式、打哪个号码。美国公司常常跨好几个时区，所以时间最好按对方的时区来说。

- 🔊 Can I call you back this afternoon?（先问能不能回电）
- 🔊 What time zone are you in?（时区）
- 🔊 Would two-thirty your time work, or is later better?（给一个具体时间）
- 🔊 Should I call your phone, or would you prefer a Teams call?（用什么方式）
- 🔊 Is the number on your profile still the best one?（打哪个号码）
- 🔊 Will you be at your laptop then? I might need to share my screen.（先问，再说原因）
- 🔊 If I can't reach you, is it okay if I leave a message in Teams?（打不通怎么办）
- 🔊 Just to confirm, I'll call you on Teams at two-thirty Eastern, right?（最后确认一遍）

### 示范对话

#### 对话：约一个回电时间（电话）

> **Agent:** Okay, Linda, I need to check with our email team before we change anything. Can I call you back this afternoon?
> **User (Linda):** Sure. I'm in meetings until two, though.
> **Agent:** No problem. What time zone are you in?
> **User (Linda):** Eastern. I'm in the Boston office.
> **Agent:** Got it. Would two-thirty your time work?
> **User (Linda):** Two-thirty works.
> **Agent:** Great. Should I call your desk phone, or would you prefer a Teams call?
> **User (Linda):** Teams is better. I might not be at my desk.
> **Agent:** Okay. Will you have your laptop with you? I might need to share my screen.
> **User (Linda):** Yeah, I'll have it.
> **Agent:** Perfect. And if I can't reach you, is it okay if I leave a message in Teams chat?
> **User (Linda):** Sure, that's fine.
> **Agent:** Great. Just to confirm, I'll call you on Teams at two-thirty Eastern, right?
> **User (Linda):** Right. Thanks, Alex.

点评：

- "What time zone are you in?" 约时间之前先问时区，然后按对方的时间来说："two-thirty your time"。这样双方都不用换算，也就不会出错。
- "Should I call your desk phone, or would you prefer a Teams call?" 二选一，对方很好回答。
- 最后用句尾问把时间、方式和时区一次确认清楚。第 15 章讲过这种复述。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问下午还是明天 | This afternoon? | Would this afternoon work, or is tomorrow better? | Would sometime this afternoon work for you, or would tomorrow be better? |
| 问时区 | Time zone? | What time zone are you in? | Just so I get the time right, which time zone are you in? |
| 问打电话还是用 Teams | Phone or Teams? | Should I call you, or would you prefer a Teams call? | Would you prefer a phone call or a Teams call? |
| 问能不能留言 | Teams message okay? | If I can't reach you, is it okay if I leave a message in Teams? | If I miss you, would it be okay to send you a message in Teams? |
| 最后确认一遍 | Two-thirty, right? | Just to confirm, I'll call you at two-thirty your time, right? | Just to confirm, I'll give you a call at two-thirty Eastern. Does that still work? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "Anytime after lunch." | 午饭以后都行 | Great. Would two o'clock your time work? |
| "I'm on the West Coast." | 我在西海岸 | Got it. So would eleven your time work? |
| "Just email me instead." | 还是发邮件给我吧 | Sure. Is your work email the best one to use? |
| "Can you call my cell instead?" | 能打我手机吗 | Sure. Is the number on your profile your cell? |
| "I'm out tomorrow." | 我明天不在 | No problem. Would Thursday morning work instead? |

### 换成 Teams 或邮件

约好以后，在 Teams 里再发一条确认。对方万一忘了，也有记录可查：

> Alex: Hi Linda, just confirming our call today at 2:30 p.m. Eastern on Teams. Please have your laptop with you, since I might need to share my screen. If that time doesn't work anymore, just let me know.

## 关单之前确认一下

### 按这个顺序问

问题解决了，工单也别急着关。先请用户亲自试一下，再问一句还有没有别的问题。用户自己确认过，工单才关得放心；顺口一问，还常常能发现他本来没打算说的事。

- 🔊 Is everything working the way it should now?（确认解决了）
- 🔊 Can you try it one more time, just to be sure?（请他再试一次）
- 🔊 Has it happened again since we fixed it?（O：有没有再出现）
- 🔊 Is there anything else that's been acting up?（还有没有别的问题）
- 🔊 Would you like me to open a separate ticket for that?（新问题另开一张工单）
- 🔊 Is it okay if I close this ticket?（征得同意再关单）
- 🔊 If it comes back, do you know how to reopen the ticket?（以后再出问题怎么办）
- 🔊 You might get a short survey by email. Would you mind filling it out?（请他填问卷）

### 示范对话

#### 对话：来柜台取修好的电脑（柜台）

> **User (Megan):** Hi, I got an email saying my laptop's ready?
> **Agent:** Yes! Hi Megan. We replaced the keyboard. Can you try typing something for me, just to be sure everything works?
> **User (Megan):** Sure… okay, all the keys work. Even the E key.
> **Agent:** Great. Are all your files and apps where you expect them to be?
> **User (Megan):** Let me look… yep, everything looks normal.
> **Agent:** Perfect. Is there anything else that's been acting up with it?
> **User (Megan):** Actually, the battery dies kind of fast. Is that normal?
> **Agent:** How long does it usually last when it's unplugged?
> **User (Megan):** Maybe two hours?
> **Agent:** That's shorter than it should be. Would you like me to open a separate ticket for the battery? That way we can keep track of it.
> **User (Megan):** Yes, please.
> **Agent:** Okay, done. And is it okay if I close the keyboard ticket?
> **User (Megan):** Sure.
> **Agent:** Great. You might get a short survey by email. Would you mind filling it out? It really helps us.

点评：

- 修好了，也要请用户当面试一下："Can you try typing something for me, just to be sure everything works?"。这一步花不了一分钟，却能省掉一次返工。
- "Is there anything else that's been acting up with it?" 收尾前给对方一个机会说出别的问题。电池的事要是没问出来，Megan 下周可能又得跑一趟。
- 新问题另开一张工单，而且先问，再说原因："Would you like me to open a separate ticket…? That way we can keep track of it."

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问是不是一切正常了 | All good? | Is everything working the way it should now? | Could you confirm everything is working as expected? |
| 请他再试一次 | Try it again? | Can you try it one more time, just to be sure? | Would you mind trying it once more, just so we're sure? |
| 问还有没有别的问题 | Anything else? | Is there anything else that's been acting up? | Is there anything else you'd like us to look at while we're at it? |
| 问能不能关单 | Can I close it? | Is it okay if I close this ticket? | Are you comfortable with us closing the ticket? |
| 请他填问卷 | Can you do the survey? | Would you mind filling out the survey? | If you have a minute, would you mind filling out the short survey? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "I think so?" | 应该好了吧 | Can you try it one more time while I'm here, just to be sure? |
| "It's fine for now." | 目前没问题 | Great. If it comes back, do you know how to reopen the ticket? |
| "Can you leave it open for a few days?" | 能先别关，过几天再说吗 | Sure. Would Friday be okay to check back? |
| "Actually, there's one more thing." | 其实还有一件事 | Sure, what's going on? |
| "What survey?" | 什么问卷 | It's a short email with three questions about today. Would you mind filling it out? |

### 换成 Teams 或邮件

当面确认完，也可以再发一封邮件留个记录，给几天观察期，到时候再关单：

> **Subject:** INC0012390 – keyboard replaced
>
> Hi Megan,
>
> The keyboard on your laptop has been replaced, and everything looked good when you picked it up. Could you let me know if anything comes up over the next few days? If everything's still working on Friday, I'll close the ticket.
>
> I've also opened a separate ticket for the battery, INC0012399. We'll be in touch about that one.
>
> Thanks,
> Alex

## 服务时间特别紧的高管

### 按这个顺序问

第 17 章讲过赶时间的高管怎么问。这里再看一个完整的例子。高管的问题未必更难，但他们的时间特别紧，身边常常还有助理帮忙打理。服务高管时，可以再客气一点，问题却要更短。先问他现在最需要什么，再给他一两个选择，让他自己决定。

- 🔊 What would be most helpful right now?（I：先问最要紧的是什么）
- 🔊 How much time do you have before your flight?（I：还有多少时间）
- 🔊 Do you have your laptop with you, or just your phone?（P：手边有什么设备）
- 🔊 When did it stop working? Was it after an update?（O、C：时间和变化）
- 🔊 Do you want to try a quick fix now, or would later be better?（给两个选择）
- 🔊 Would it be easier if I came up to your office?（提出当面处理）
- 🔊 Is there someone, like your assistant, I should keep in the loop?（要不要知会助理）
- 🔊 What's the best way to update you, a quick text or an email?（怎么告诉他进展）

### 示范对话

#### 对话：登机前收不到工作邮件（电话）

> **User (Diane):** Hi, this is Diane Brooks. My work email stopped showing up on my phone, and I board in thirty minutes.
> **Agent:** Hi Diane, this is Alex. Let's get you sorted before you board. Quick thing first: could I get your employee ID? It's just to verify your account.
> **User (Diane):** Sure, it's 10-44-27.
> **Agent:** Thanks. What would be most helpful right now? Getting your email back on your phone, or something specific in your inbox?
> **User (Diane):** I need to approve a contract that's sitting in my inbox.
> **Agent:** Got it. Do you have your laptop with you, or just your phone?
> **User (Diane):** Both, but my laptop's dead.
> **Agent:** Okay, so the phone it is. When did your email stop working? Was it after an update?
> **User (Diane):** Yes, my phone updated last night.
> **Agent:** That's probably it. The quickest fix is to remove your work account from Outlook and add it back. It takes about two minutes. Do you want to try that now, or would you rather do it after you land?
> **User (Diane):** Now.
> **Agent:** Okay. In Outlook, tap your initials in the top left, then the gear icon, then your work account, and choose Delete Account. Don't worry, it only removes it from this phone.
> **User (Diane):** Okay. It's gone.
> **Agent:** Now add your work account back. It'll ask you to approve the sign-in in Authenticator.
> **User (Diane):** Okay… approved. There's my inbox.
> **Agent:** Great. Is the contract email there?
> **User (Diane):** Yes. Perfect.
> **Agent:** Is there anything else you need before your flight?
> **User (Diane):** No, that's it.
> **Agent:** Okay. Would you like me to send a quick note to your assistant about what we did, in case it happens again?
> **User (Diane):** Yes, please. It's Hannah.
> **Agent:** Will do. Have a good flight.

点评：

- 时间很紧的人，先问 "What would be most helpful right now?"。Diane 真正要做的是批准那份合同，手机邮件能不能完全恢复倒在其次。弄清楚这一点，就知道先做什么、做到什么程度就够了。
- "Do you want to try that now, or would you rather do it after you land?" 给了两个选择，还说明只要两分钟。高管通常希望自己决定怎么安排时间。
- 让她删账号之前，Alex 先说了一句 "Don't worry, it only removes it from this phone."。提前打消顾虑，对方操作起来就放心了。
- 结束前主动提出 "Would you like me to send a quick note to your assistant…?"。把助理拉进来，下次再出同样的事，处理起来会快很多。
- 可以再客气一点，问题本身却要短。对方时间紧，绕弯子反而失礼（第 11 章）。

### 三档说法

| 中文意思 | 基础 | 自然 | 得体 |
|---|---|---|---|
| 问他现在最需要什么 | What do you need? | What would be most helpful right now? | What's the most important thing to get working for you right now? |
| 问还有多少时间 | How much time? | How much time do you have before your flight? | How much time do we have to work with? |
| 给两个选择 | Now or later? | Do you want to try that now, or later? | Would you like to try it now, or would later be better? |
| 问要不要知会助理 | Should I tell your assistant? | Would you like me to send a note to your assistant? | Would it be helpful if I kept your assistant in the loop? |
| 问怎么告诉他进展 | Text or email? | What's the best way to update you, a text or an email? | How would you prefer that I keep you updated? |

### 用户可能这么说

| 用户说 | 意思 | 你可以接着问 |
|---|---|---|
| "I don't have time for this." | 我没时间弄这个 | Understood. What's the one thing you need working right now? |
| "Just fix it." | 直接修好就行 | Absolutely. Is it okay if I connect remotely while you keep working? |
| "Talk to my assistant." | 跟我助理说吧 | Sure. What's the best way to reach them? |
| "This has to work for the board meeting." | 开董事会的时候必须能用 | Got it. What time does the meeting start? |
| "Why does this keep happening?" | 怎么老出这种事 | That's a fair question. Would it help if I looked into it and sent you a short summary? |

### 换成 Teams 或邮件

事后给助理发一封邮件，说明发生了什么，以及下次碰到该怎么办：

> **Subject:** Diane's email on her phone – fixed
>
> Hi Hannah,
>
> Quick note so you're in the loop. Diane's work email stopped showing up on her phone after an update last night. We fixed it by removing her work account from Outlook and adding it back.
>
> If it happens again, could you let us know right away? Just mention it's for Diane, and we'll make it a priority.
>
> Thanks,
> Alex

## 练一练

**练习 1：最快判断是不是大面积故障。** 用户说 "SharePoint won't load." 下面哪个问题最能快速判断是不是大面积故障？

1. Have you tried clearing your browser cache?
2. Is anyone else around you having the same problem?
3. What does the error say, exactly?

<details markdown="1"><summary>看答案</summary>

第 2 个。周围的人都打不开的话，问题多半不在这台电脑上，清缓存也没用。第 1、3 个也有用，但应该放在后面问。

</details>

**练习 2：写一条跟进消息。** 一张打印机的工单，用户三天没回复了。在 Teams 里给他发一条简短的跟进。

<details markdown="1"><summary>参考写法</summary>

Hi Tom, just checking in on your printer ticket. Is it still giving you trouble, or is it working now? No rush, just let me know when you get a chance.

</details>

**练习 3：约回电并确认。** 用户在西海岸，你们约好明天上午十点（他那边的时间）用 Teams 通话。说一句确认的话。

<details markdown="1"><summary>参考说法</summary>

Just to confirm, I'll call you on Teams tomorrow at ten Pacific, right?

Pacific 指美国西海岸的太平洋时间，东海岸是 Eastern，中部是 Central。

</details>

**练习 4：看回答，想问句。** 下面是用户的回答，你刚才问的是什么？

1. "Yeah, the whole row."
2. "Eastern."
3. "Kind of? It dropped once this morning."
4. "Just approving that contract."
5. "Actually, the battery dies kind of fast."

<details markdown="1"><summary>看答案</summary>

1. Is anyone else around you having the same problem?
2. What time zone are you in?
3. Did that fix it, or is it still the same?（或者 Is it still happening?）
4. What would be most helpful right now?
5. Is there anything else that's been acting up?

</details>

## 上班试试

今天找一张两天以上没有回复的工单，在 Teams 里发一条跟进："Is it still happening, or is it working now?"。另外，每关一张工单之前，都先问一句 "Is there anything else that's been acting up?"。

## 记忆卡片

| 中文意思 | English | 对方可能的回答 |
|---|---|---|
| 您周围还有别人遇到同样的问题吗？ | Is anyone else around you having the same problem? | Yeah, the whole row. |
| 大概几点开始不能用的？ | Roughly what time did it stop working? | Right around nine. |
| 网页版能用吗，还是一样？ | Does it work in the browser, or is it the same there? | Nope, same thing. |
| 这影响您工作吗，还是暂时还能凑合？ | Is this stopping you from working, or can you get by for now? | I have a client call at ten. |
| 恢复以后怎么通知您最方便？ | What's the best way to reach you when it's back up? | Just email me. |
| 我发给您的步骤您试了吗？ | Were you able to try the steps I sent? | I did the first one. |
| 解决了吗，还是还一样？ | Did that fix it, or is it still the same? | It's better, mostly. |
| 也就是说好一些了，但还没完全好，对吧？ | So it's better, but not completely fixed, right? | Yeah, pretty much. |
| 您今天什么时间最方便？ | What time works best for you today? | Maybe after three? |
| 您在哪个时区？ | What time zone are you in? | Eastern. |
| 打您电话，还是用 Teams？ | Should I call your phone, or would you prefer a Teams call? | Teams is better. |
| 我确认一下：东部时间两点半，用 Teams 打给您，对吧？ | Just to confirm, I'll call you on Teams at two-thirty Eastern, right? | Right. |
| 您能再试一次吗？确认一下。 | Can you try it one more time, just to be sure? | Sure. Yep, it works. |
| 还有别的不太正常的地方吗？ | Is there anything else that's been acting up? | Actually, the battery dies fast. |
| 这张工单我可以关了吗？ | Is it okay if I close this ticket? | Sure, go ahead. |
| 您现在最需要的是什么？ | What would be most helpful right now? | I need to approve a contract. |
| 要不要我给您的助理发个说明？ | Would you like me to send a quick note to your assistant? | Yes, please. It's Hannah. |

## 小结

十分钟里接到好几个同样的电话，要尽早想到是不是大面积故障。最快的判断办法是问 "Is anyone else around you having the same problem?"。确定是故障以后，就别再逐项排查，记下地点、时间和影响，告诉对方下一步会怎样。跟进没有回复的工单，问题要短，最好一句话就能答，比如 "Is it still happening, or is it working now?"。约回电时确认时间、方式和号码，跨时区的按对方的时间说。关单前请用户再试一次，再问一句还有没有别的问题。服务高管时，先问他现在最需要什么，再给他选择。
