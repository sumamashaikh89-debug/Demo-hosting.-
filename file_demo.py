‎// ✅ Simple Telegram Bot (Single File)
‎
‎const { Telegraf } = require("telegraf");
‎
‎// 👇 Yahan apna Bot Token paste karo
‎const bot = new Telegraf("8406960884:AAHJ8S7l7hTrC47ft9LzfrygJzdyKg-nlHw");
‎
‎// ✅ Start Command
‎bot.start((ctx) => {
‎  ctx.reply("👋 Assalam o Alaikum!\nMain aap ka simple Telegram bot hoon 😊");
‎});
‎
‎// ✅ Help Command
‎bot.help((ctx) => {
‎  ctx.reply("🆘 Commands:\n/start - Bot start\n/help - Help lo");
‎});
‎
‎// ✅ Jo bhi msg bhejo, bot wapas reply kare
‎bot.on("text", (ctx) => {
‎  const userMsg = ctx.message.text;
‎  ctx.reply("Aap ne yeh bheja:\n" + userMsg);
‎});
‎
‎// ✅ Bot run karo
‎bot.launch();
‎
‎console.log("✅ Bot chalu ho chuka hai...");
‎