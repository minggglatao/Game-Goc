import random 
import json
import asyncio
from keep_alive import keep_alive
import discord 
from discord.ext import commands
import os
global số

số = 0

TOKEN = os.environ['TOKEN']
client = commands.Bot(command_prefix="c",help_command=None) # thay prefix

@client.command()
async def setrd(ctx,amount=None): # setrandomm #  if not ctx.guild.roles == 927233764470456320:
  if not ctx.guild.id == 932297151797682176:#id server
         return
  user = ctx.author     
  await openrd(user)       
  global num
  global tu      
  amount = int(amount)
  num = amount
     
  await ctx.reply(f"**{ctx.author.name}** Bạn đã set rd cây này là , **__{amount}__** ") 
  await updaterd(ctx.author,amount,"rd")
  await updaterd(ctx.author,1,"tu")

@client.command(aliases = ["random"])
async def rd(ctx,amount=None):
   if amount == None:
           await ctx.reply("**Bạn hãy cho mình một số để random đi ví dụ xrd 999 hoặc xrandom 999**")
           return
   amount = int(amount)        
   rd = random.randrange(1, amount) 
   role = discord.utils.get(ctx.guild.roles, name="Setbot") # tên role để bịp rd được
   if role in ctx.author.roles:   
    
    await openrd(ctx.author) 
    users = await getrd()       
    tu = users[str(ctx.author.id)]["tu"]
            
    if tu == 1:
     
            
     s = users[str(ctx.author.id)]["rd"]
     rd = s   
     await updaterd(ctx.author,0,"tu")
       # mention
   await ctx.reply(f" **{ctx.author.name}** đã ăn cứt : **__{rd}__** lần ")          
    # ở đây  @client.command()
@client.command()
async def setbc(ctx,a,a1,a2):
 if not ctx.guild.id ==  932297151797682176: #id server
         return
 global ab
 global ac
 global ad
 global số     
 ab = a
 ac = a1  
 ad = a2    
 số = 1       
 await ctx.reply(f"**{ctx.author.name}** bạn đã set bầu cua là {a} {a1} {a2}") 
@client.command(aliases=["baucua"])
async def bc(ctx):
  role = discord.utils.get(ctx.guild.roles, name="Setbot") # tên role để lắc được
  if role in ctx.author.roles:   
   msg = await ctx.send(" <a:lacbaugaem:921450317588086876><a:lacbaugaem:921450317588086876><a:lacbaugaem:921450317588086876>    ")
   msg1 = await ctx.send(" **Hãy ngồi xuống và bình tĩnh chờ kết quả...**")     
   await asyncio.sleep(3)
   
   global ab 
   global ac
   global ad
   global số  
   hq = random.choice(["Bầu","Cua","Cá","Gà","Nai","Tôm"])
   hq1 = random.choice(["Bầu","Cua","Cá","Gà","Nai","Tôm"])
   hq2 = random.choice(["Bầu","Cua","Cá","Gà","Nai","Tôm"])
   if số == 1:
    hq = ac
    hq1 = ab
    hq2 = ad 
    số = 0       
   #thy emoji bầu cua tại đây
   await msg.edit(content=f"{hq} <a:lacbaugaem:921450317588086876> <a:lacbaugaem:921450317588086876>   ".replace("Gà","<:conga:930053207831498752>   ").replace("Bầu","<:conbau:930052135767400479>   ").replace("Cá","<:concad:930052506313175051>   ").replace("Nai","<:connaid:930052552203075614>   ").replace("Tôm","<:contomd:930052444958892062>   ").replace("Cua","<:concacd:930052091785932810>   ").replace("fuck","<:fucku:902077892140367882>"))
   await asyncio.sleep(3) 
   await msg.edit(content=f"{hq} {hq1} <a:lacbaugaem:921450317588086876> ".replace("Gà","<:conga:930053207831498752>  ").replace("Bầu","<:conbau:930052135767400479>  ").replace("Cá","<:concad:930052506313175051>   ").replace("Nai","<:connaid:930052552203075614>  ").replace("Tôm","<:contomd:930052444958892062>  ").replace("Cua","<:concacd:930052091785932810>  ").replace("fuck","<:fucku:902077892140367882>"))
   await asyncio.sleep(3) 
   await msg.edit(content=f"{hq} {hq1} {hq2} ".replace("Gà","<:conga:930053207831498752>  ").replace("Bầu","<:conbau:930052135767400479>  ").replace("Cá","<:concad:930052506313175051>  ").replace("nai","<:connaid:930052552203075614>  ").replace("Tôm","<:contomd:930052444958892062> ").replace("Cua","<:concacd:930052091785932810>  ").replace("fuck","<:fucku:902077892140367882>").replace("Nai","<:connaid:930052552203075614>  ") )
   # kết quả
   await msg1.edit(content=f" <a:pickk:923537936174161921> ** {hq}  • {hq1}  • {hq2} ** <a:pickk:923537936174161921>  ")
   await ctx.send(f"**__Kết Quả :__ {hq} • {hq1} • {hq2}** ")
  else:  
   await ctx.send(f" {ctx.author.mention} **Bạn không đủ quyền hạn để chơi game này**"

)

async def openrd(user):

    users = await getrd()
    if str(user.id) in users:
        return False
    else:
        users[str(user.id)] = {}
        users[str(user.id)]["rd"] = 0
        users[str(user.id)]["tu"] = 0
        
    with open("rd.json", "w") as f:
        json.dump(users,f)
    return True

async def getrd():
    with open("rd.json", "r") as f:
        users = json.load(f)

    return users

async def updaterd(user, change=0,mode = 'wallet'):

    users = await getrd()

    users[str(user.id)][mode] = change

    with open("rd.json", "w") as f:
        json.dump(users,f)

    bal = users[str(user.id)]["rd"]


    return bal
keep_alive()          
client.run(TOKEN)

