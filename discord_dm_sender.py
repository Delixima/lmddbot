import discord
from discord.ext import commands
import asyncio

# Configuration
TOKEN = 'VOTRE_TOKEN_BOT_ICI'  # Remplacez par votre token de bot Discord

# Créer une instance du bot
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot connecté en tant que {bot.user}')
    
    # Liste des IDs Discord des destinataires
    user_ids = [
        123456789012345678,  # Remplacez par les vrais IDs Discord
        234567890123456789,
        # Ajoutez autant d'IDs que nécessaire
    ]
    
    # Le message à envoyer
    message_content = """
Bonjour !

Ceci est un message automatique envoyé via un bot Discord.

Cordialement,
Votre Bot
    """
    
    # Envoyer le message à chaque utilisateur
    for user_id in user_ids:
        try:
            user = await bot.fetch_user(user_id)
            await user.send(message_content)
            print(f'Message envoyé avec succès à {user.name}#{user.discriminator}')
            
            # Attendre un peu entre chaque envoi pour éviter le rate limiting
            await asyncio.sleep(1)
            
        except discord.Forbidden:
            print(f'Impossible d\'envoyer un message à l\'utilisateur {user_id} (DMs fermés ou bot bloqué)')
        except discord.HTTPException as e:
            print(f'Erreur HTTP lors de l\'envoi à {user_id}: {e}')
        except Exception as e:
            print(f'Erreur inattendue avec {user_id}: {e}')
    
    print('\nTous les messages ont été envoyés !')
    await bot.close()

# Lancer le bot
bot.run(TOKEN)
