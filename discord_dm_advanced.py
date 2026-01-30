import discord
from discord.ext import commands
import asyncio
import json
import os

# Configuration
TOKEN = 'MTQ2Njg3NTMyNTcxMDMzNjI5Mw.G21z7O.f6lXyeRrHNvExgnZKgUxpUhfZdjIAnoQ-DRn_Q'

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

class DMSender:
    def __init__(self, bot):
        self.bot = bot
    
    async def send_dm_to_users(self, user_ids: list, message: str, embed: discord.Embed = None):
        """
        Envoie un message privé à une liste d'utilisateurs
        
        Args:
            user_ids: Liste des IDs Discord
            message: Le message texte à envoyer
            embed: Un embed Discord optionnel
        
        Returns:
            dict: Statistiques d'envoi
        """
        stats = {
            'success': 0,
            'failed': 0,
            'forbidden': 0,
            'not_found': 0
        }
        
        for user_id in user_ids:
            try:
                user = await self.bot.fetch_user(user_id)
                
                if embed:
                    await user.send(content=message, embed=embed)
                else:
                    await user.send(message)
                
                print(f'✅ Message envoyé à {user.name} (ID: {user_id})')
                stats['success'] += 1
                
                # Anti rate-limiting
                await asyncio.sleep(1)
                
            except discord.Forbidden:
                print(f'❌ DMs fermés pour l\'utilisateur {user_id}')
                stats['forbidden'] += 1
                
            except discord.NotFound:
                print(f'❌ Utilisateur {user_id} introuvable')
                stats['not_found'] += 1
                
            except Exception as e:
                print(f'❌ Erreur avec {user_id}: {e}')
                stats['failed'] += 1
        
        return stats

# Initialiser le sender
dm_sender = DMSender(bot)

@bot.event
async def on_ready():
    print(f'✅ Bot connecté : {bot.user.name}')
    print(f'ID du bot : {bot.user.id}')
    print('-----------------------------------')

@bot.command(name='sendpm')
@commands.has_permissions(administrator=True)
async def send_private_message(ctx, user_ids: str, *, message: str):
    """
    Commande pour envoyer un MP à un ou plusieurs utilisateurs
    Usage: !sendpm ID1,ID2,ID3 Votre message ici
    """
    # Convertir les IDs en liste
    try:
        ids = [int(id.strip()) for id in user_ids.split(',')]
    except ValueError:
        await ctx.send('❌ Format d\'ID invalide. Utilisez : !sendpm ID1,ID2,ID3 Message')
        return
    
    await ctx.send(f'📤 Envoi en cours à {len(ids)} utilisateur(s)...')
    
    # Envoyer les messages
    stats = await dm_sender.send_dm_to_users(ids, message)
    
    # Rapport
    report = f"""
**Rapport d'envoi :**
✅ Succès : {stats['success']}
❌ Échecs : {stats['failed']}
🔒 DMs fermés : {stats['forbidden']}
👻 Introuvables : {stats['not_found']}
    """
    await ctx.send(report)

@bot.command(name='sendembed')
@commands.has_permissions(administrator=True)
async def send_embed_message(ctx, user_ids: str, title: str, *, description: str):
    """
    Envoie un embed à un ou plusieurs utilisateurs
    Usage: !sendembed ID1,ID2 "Titre" Description
    """
    try:
        ids = [int(id.strip()) for id in user_ids.split(',')]
    except ValueError:
        await ctx.send('❌ Format d\'ID invalide.')
        return
    
    # Créer un embed
    embed = discord.Embed(
        title=title,
        description=description,
        color=discord.Color.blue()
    )
    embed.set_footer(text=f"Envoyé par {ctx.author.name}")
    
    await ctx.send(f'📤 Envoi de l\'embed à {len(ids)} utilisateur(s)...')
    
    stats = await dm_sender.send_dm_to_users(ids, "", embed=embed)
    
    report = f"✅ {stats['success']} envoyé(s) | ❌ {stats['failed']} échec(s)"
    await ctx.send(report)

# Script autonome (sans commandes)
async def send_mass_dm():
    """
    Fonction pour envoyer des DMs automatiquement au démarrage
    """
    await bot.wait_until_ready()
    
    # Configuration de votre campagne de messages
    user_ids = [
        # Ajoutez les IDs ici
        # 123456789012345678,
        # 234567890123456789,
    ]
    
    message = """
Bonjour,

Ceci est un message automatisé.

Cordialement
    """
    
    # Décommenter pour activer l'envoi automatique
    # stats = await dm_sender.send_dm_to_users(user_ids, message)
    # print(f"\n📊 Résultats: {stats['success']} envoyés, {stats['failed']} échecs")
    # await bot.close()

# Lancer le bot
if __name__ == '__main__':
    # bot.loop.create_task(send_mass_dm())  # Décommenter pour envoi auto
    bot.run(TOKEN)
