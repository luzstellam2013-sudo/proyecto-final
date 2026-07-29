import discord
from discord.ext import commands
from googletrans import Translator

mensaje = ""  # Ultimo mensaje normal visto en el canal

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="/", intents=intents)
translator = Translator()

# Idioma predeterminado de cada usuario: {user_id: "en"}
idioma_usuario = {}

LISTA_IDIOMAS = (
    "Codigos de idioma disponibles:\n"
    "en - Ingles\n"
    "es - Espanol\n"
    "fr - Frances\n"
    "pt - Portugues\n"
    "de - Aleman\n"
    "it - Italiano\n"
    "ja - Japones\n"
    "ko - Coreano\n"
    "zh-cn - Chino (simplificado)"
)


@bot.event
async def on_ready():
    print(f"Hemos iniciado sesion como {bot.user}")


@bot.event
async def on_message(message):
    global mensaje

    if message.author == bot.user:
        return

    if not message.content.startswith("/"):
        mensaje = message.content

    await bot.process_commands(message)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return

    if ctx.command and ctx.command.has_error_handler():
        return

    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"Falta un argumento: {error.param.name}")
        return

    print(f"Error no manejado: {error}")


@bot.command()
async def hello(ctx):
    await ctx.send("Hi!")


@bot.command()
async def bye(ctx):
    await ctx.send("bye")


@bot.command(name="traducir")
async def traducir(ctx, idioma: str = None):
    """Primer comando: configura el idioma predeterminado."""
    usuario_id = ctx.author.id

    if idioma is None:
        if usuario_id not in idioma_usuario:
            await ctx.send(
                f"Hola {ctx.author.mention}. A que idioma quieres "
                f"traducir por defecto?\n\n{LISTA_IDIOMAS}\n\n"
                "Vuelve a escribir: `/traducir <codigo_idioma>`\n"
                "Ejemplo: `/traducir en`"
            )
        else:
            idioma_actual = idioma_usuario[usuario_id]
            await ctx.send(
                f"Tu idioma predeterminado es **{idioma_actual}**.\n"
                "Usa `/traducir_anterior` o `/traducir_respuesta`.\n"
                "Para cambiarlo: `/change-idioma <idioma>`."
            )
        return

    idioma_usuario[usuario_id] = idioma
    await ctx.send(
        f"Listo, {ctx.author.mention}. Idioma predeterminado: **{idioma}**.\n"
        "Usa `/traducir_anterior` o `/traducir_respuesta` para traducir.\n"
        "Para cambiarlo despues: `/change-idioma <idioma>`."
    )


@bot.command(name="change-idioma")
async def change_idioma(ctx, idioma: str = None):
    if idioma is None:
        await ctx.send(
            "Uso correcto: `/change-idioma <idioma>`\n"
            "Ejemplo: `/change-idioma fr`\n\n"
            f"{LISTA_IDIOMAS}"
        )
        return

    idioma_usuario[ctx.author.id] = idioma
    await ctx.send(f"Tu idioma predeterminado se actualizo a **{idioma}**")


def obtener_idioma_usuario(ctx):
    return idioma_usuario.get(ctx.author.id)


@bot.command()
async def traducir_anterior(ctx):
    """Traduce el ultimo mensaje guardado en la variable mensaje."""
    idioma_final = obtener_idioma_usuario(ctx)
    if not idioma_final:
        await ctx.send(
            "Aun no tienes idioma predeterminado. Usa `/traducir <idioma>`."
        )
        return

    if not mensaje:
        await ctx.send("No hay ningun mensaje anterior para traducir.")
        return

    try:
        traduccion = translator.translate(mensaje, dest=idioma_final)
        await ctx.send(f"Traduccion al **{idioma_final}**:\n{traduccion.text}")
    except Exception as e:
        await ctx.send(f"Ocurrio un error al traducir: {e}")


@bot.command()
async def traducir_respuesta(ctx):
    idioma_final = obtener_idioma_usuario(ctx)
    if not idioma_final:
        await ctx.send(
            "Aun no tienes idioma predeterminado. Usa `/traducir <idioma>`."
        )
        return

    if ctx.message.reference is None:
        await ctx.send(
            "Debes responder (reply) al mensaje que quieres traducir."
        )
        return

    ref_id = ctx.message.reference.message_id
    mensaje_original = await ctx.channel.fetch_message(ref_id)
    texto_original = mensaje_original.content

    if not texto_original:
        await ctx.send("El mensaje al que respondiste no tiene texto.")
        return

    try:
        traduccion = translator.translate(texto_original, dest=idioma_final)
        await ctx.send(f"Traduccion al **{idioma_final}**:\n{traduccion.text}")
    except Exception as e:
        await ctx.send(f"Ocurrio un error al traducir: {e}")


@bot.command()
async def idiomas(ctx):
    await ctx.send(LISTA_IDIOMAS)


bot.run("TOKEN")
