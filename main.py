
import os
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")

BLOXLINK_URL = "https://blox.link/verify"


# =====================================
# KIMSTUDIO VERIFY BUTTON
# =====================================

class VerifyView(discord.ui.View):

    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="Verify Now",
        emoji="🌸",
        style=discord.ButtonStyle.success,
        custom_id="kimstudio:verify"
    )
    async def verify(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        view = discord.ui.View()

        view.add_item(
            discord.ui.Button(
                label="Open Bloxlink",
                emoji="🔗",
                style=discord.ButtonStyle.link,
                url=BLOXLINK_URL
            )
        )

        await interaction.response.send_message(
            embed=discord.Embed(
                title="🌸 KimStudio Verification",
                description=(
                    "Welcome to **KimStudio!**\n\n"
                    "✨ Click the button below to connect "
                    "your Roblox account with Bloxlink.\n\n"
                    "🎮 Complete verification to access the server!"
                ),
                color=discord.Color.from_rgb(255, 153, 204)
            ),
            view=view,
            ephemeral=True
        )


# =====================================
# BOT
# =====================================

class KimStudioBot(commands.Bot):

    def __init__(self):

        super().__init__(
            command_prefix="!",
            intents=discord.Intents.default()
        )

    async def setup_hook(self):

        self.add_view(VerifyView())

        guild = discord.Object(id=int(GUILD_ID))

        self.tree.copy_global_to(guild=guild)

        synced = await self.tree.sync(guild=guild)

        print(f"Synced {len(synced)} commands!")


bot = KimStudioBot()


@bot.event
async def on_ready():

    print("================================")
    print(f"🌸 Bot Online: {bot.user}")
    print("✨ KIMSTUDIO IS ONLINE!")
    print("================================")


# =====================================
# SETUP VERIFY
# =====================================

@bot.tree.command(
    name="setupverify",
    description="Create KimStudio verification panel"
)
@app_commands.checks.has_permissions(manage_guild=True)
@app_commands.describe(
    channel="Choose verification channel"
)
async def setupverify(
    interaction: discord.Interaction,
    channel: discord.TextChannel = None
):

    target = channel or interaction.channel

    embed = discord.Embed(
        title="🌸 KIMSTUDIO",
        description=(
            "# ✨ ROBLOX VERIFICATION\n\n"
            "Welcome to **KimStudio **\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "🎮 **HOW TO VERIFY**\n\n"
            "```"
            "1. Press the Verify Now button.\n"
            "2. Open Bloxlink verification.\n"
            "3. Connect your Roblox account.\n"
            "4. Complete the verification process."
            "```\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "💜 Verify your account to unlock "
            "the KimStudio community!\n\n"
            "🌷 Enjoy your stay!"
        ),
        color=discord.Color.from_rgb(186, 130, 255)
    )

    embed.set_thumbnail(url=bot.user.display_avatar.url)

    embed.set_footer(
        text="KimStudio • Roblox Verification",
        icon_url=bot.user.display_avatar.url
    )

    await target.send(
        embed=embed,
        view=VerifyView()
    )

    await interaction.response.send_message(
        f"🌸 KimStudio Verify Panel created in {target.mention}!",
        ephemeral=True
    )


# =====================================
# ERROR HANDLER
# =====================================

@setupverify.error
async def setupverify_error(
    interaction: discord.Interaction,
    error: app_commands.AppCommandError
):

    if isinstance(error, app_commands.MissingPermissions):
        message = "❌ You need Manage Server permission."
    else:
        message = f"❌ Error: {error}"

    if interaction.response.is_done():
        await interaction.followup.send(
            message,
            ephemeral=True
        )
    else:
        await interaction.response.send_message(
            message,
            ephemeral=True
        )


# =====================================
# START BOT
# =====================================

if not TOKEN:
    raise RuntimeError("Missing DISCORD_TOKEN in .env")

if not GUILD_ID:
    raise RuntimeError("Missing GUILD_ID in .env")

bot.run(TOKEN)
