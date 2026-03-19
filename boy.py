import discord
from discord.ext import commands
import asyncio
import os

TOKEN = os.getenv('BOT_TOKEN')

intents = discord.Intents.default()
intents.members = True
intents.voice_states = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

# KANALLARIN VE ROLLER
WELCOME_CHANNEL_ID = 1483984367759130634  # Hoş geldin kanalı
VOICE_CHANNEL_ID = 1483963009138426007    # Ses kanalı
AUTO_ROLE_ID = 123456789012345678         # Rol ID (değiştir)

@bot.event
async def on_ready():
    print(f'{bot.user} çalışıyor!')
    # Sese bağlan
    channel = bot.get_channel(VOICE_CHANNEL_ID)
    if channel:
        try:
            await channel.connect()
            print(f"{channel.name} kanalına bağlanıldı")
        except:
            pass

@bot.event
async def on_member_join(member):
    """Yeni üye gelince otorol ver + hoş geldin mesajı"""
    # Otorol ver
    if AUTO_ROLE_ID:
        role = member.guild.get_role(AUTO_ROLE_ID)
        if role:
            try:
                await member.add_roles(role)
            except:
                pass
    
    # Hoş geldin mesajı
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel:
        await channel.send(f"🎉 {member.mention} sunucuya katıldı! Hoş geldin!")

@bot.event
async def on_member_remove(member):
    """Üye ayrılınca mesaj at"""
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel:
        await channel.send(f"👋 **{member.name}** sunucudan ayrıldı.")

@bot.event
async def on_voice_state_update(member, before, after):
    """Bot atılırsa geri bağlan"""
    if member == bot.user and after.channel is None:
        await asyncio.sleep(3)
        channel = bot.get_channel(VOICE_CHANNEL_ID)
        if channel:
            await channel.connect()

@bot.command(name='durum')
async def status(ctx):
    """Bot durumunu göster"""
    # Ses durumu
    ses = "❌ Seste değil"
    if bot.voice_clients:
        ses = f"✅ {bot.voice_clients[0].channel.name} kanalında"
    
    # Otorol durumu
    rol = "❌ Ayarlanmamış"
    if AUTO_ROLE_ID:
        r = ctx.guild.get_role(AUTO_ROLE_ID)
        rol = f"✅ @{r.name}" if r else "⚠️ Rol bulunamadı"
    
    await ctx.send(f"**Bot Durumu:**\n🔊 {ses}\n📋 Otorol: {rol}")

@bot.command(name='otorol')
async def set_autorole(ctx, role: discord.Role = None):
    """Otorol ayarla"""
    global AUTO_ROLE_ID
    if role:
        AUTO_ROLE_ID = role.id
        await ctx.send(f"✅ Otorol **@{role.name}** olarak ayarlandı!")
    else:
        await ctx.send("❌ Bir rol etiketle! Örnek: `!otorol @Üye`")

bot.run(TOKEN)
