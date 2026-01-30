# Discord DM Sender - Guide d'utilisation

## 📋 Prérequis

1. **Python 3.8+** installé sur votre machine
2. **Un bot Discord** créé sur le Discord Developer Portal
3. **Le token de votre bot**

## 🔧 Installation

### 1. Installer discord.py

```bash
pip install discord.py
```

### 2. Créer un bot Discord

1. Allez sur https://discord.com/developers/applications
2. Cliquez sur "New Application"
3. Donnez un nom à votre application
4. Allez dans l'onglet "Bot"
5. Cliquez sur "Add Bot"
6. Copiez le token (gardez-le secret !)

### 3. Activer les intents nécessaires

Dans l'onglet "Bot" :
- ✅ Activez "MESSAGE CONTENT INTENT"
- ✅ Activez "SERVER MEMBERS INTENT"

### 4. Inviter le bot sur votre serveur

1. Allez dans "OAuth2" > "URL Generator"
2. Cochez :
   - Scopes : `bot`
   - Bot Permissions : `Send Messages`, `Read Messages/View Channels`
3. Copiez l'URL générée et ouvrez-la dans votre navigateur
4. Sélectionnez votre serveur et autorisez

## 📝 Comment obtenir l'ID Discord d'un utilisateur

### Méthode 1 : Mode développeur
1. Dans Discord : Paramètres utilisateur > Avancés
2. Activez "Mode développeur"
3. Faites clic droit sur un utilisateur > "Copier l'identifiant"

### Méthode 2 : Mention
1. Tapez `\@utilisateur` dans un canal
2. L'ID apparaîtra : `<@123456789012345678>`

## 🚀 Utilisation

### Version simple (discord_dm_sender.py)

1. Ouvrez le fichier
2. Remplacez `VOTRE_TOKEN_BOT_ICI` par votre token
3. Modifiez la liste `user_ids` avec les IDs des destinataires
4. Modifiez `message_content` avec votre message
5. Lancez : `python discord_dm_sender.py`

### Version avancée (discord_dm_advanced.py)

#### Mode commande (bot actif sur serveur)

1. Configurez le token
2. Lancez : `python discord_dm_advanced.py`
3. Utilisez les commandes dans Discord :

**Envoyer un message simple :**
```
!sendpm 123456789012345678,234567890123456789 Bonjour à tous !
```

**Envoyer un embed :**
```
!sendembed 123456789012345678 "Titre du message" Description complète ici
```

#### Mode autonome (envoi automatique)

1. Dans le fichier, ajoutez les IDs dans `user_ids`
2. Modifiez le `message`
3. Décommentez la ligne `stats = await dm_sender.send_dm_to_users(...)`
4. Décommentez `bot.loop.create_task(send_mass_dm())`
5. Lancez le script

## ⚠️ Limitations et avertissements

### Limites de Discord
- **Rate limiting** : Discord limite le nombre de messages envoyés
- Le script attend 1 seconde entre chaque envoi pour éviter les blocages
- Maximum ~50 DMs/minute recommandé

### Cas d'échec possibles
- ❌ L'utilisateur a bloqué le bot
- ❌ L'utilisateur a désactivé les DMs provenant du serveur
- ❌ L'ID est invalide ou l'utilisateur n'existe pas
- ❌ Le bot n'a pas les permissions nécessaires

### Bonnes pratiques
- ✅ Ne spammez pas les utilisateurs
- ✅ Respectez les CGU de Discord
- ✅ Prévenez les utilisateurs qu'ils recevront des messages
- ✅ Offrez un moyen de se désinscrire
- ⚠️ L'envoi massif non sollicité peut faire bannir votre bot

## 🔒 Sécurité

**IMPORTANT** : Ne partagez JAMAIS votre token de bot !

Pour plus de sécurité, utilisez un fichier `.env` :

```python
# Installez python-dotenv
pip install python-dotenv

# Créez un fichier .env
TOKEN=votre_token_ici

# Dans votre code Python
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv('TOKEN')
```

## 📊 Exemple de sortie

```
✅ Bot connecté : MonBot
ID du bot : 987654321098765432
-----------------------------------
✅ Message envoyé à Utilisateur1 (ID: 123456789012345678)
✅ Message envoyé à Utilisateur2 (ID: 234567890123456789)
❌ DMs fermés pour l'utilisateur 345678901234567890

📊 Résultats: 2 envoyés, 1 échecs
```

## 🆘 Dépannage

**Le bot ne se connecte pas**
- Vérifiez que le token est correct
- Vérifiez votre connexion Internet

**Messages non reçus**
- Vérifiez que les IDs sont corrects
- Vérifiez que l'utilisateur accepte les DMs
- Vérifiez les permissions du bot

**Erreur de rate limit**
- Augmentez le délai dans `await asyncio.sleep(1)`
- Réduisez le nombre d'envois simultanés

## 📚 Ressources

- [Documentation discord.py](https://discordpy.readthedocs.io/)
- [Discord Developer Portal](https://discord.com/developers/docs)
- [Guide Discord.py](https://guide.pycord.dev/)
