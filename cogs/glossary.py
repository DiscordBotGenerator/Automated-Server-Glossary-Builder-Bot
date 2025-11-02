import discord
from discord.ext import commands

class Glossary(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.glossary = {}

    @commands.command(name='define', help='Adds a term and its definition to the glossary.')
    async def define(self, ctx, term: str, *, definition: str):
        """Adds a term and its definition to the glossary."""
        self.glossary[term.lower()] = definition
        await ctx.send(f'Term `{term}` added to the glossary.')

    @commands.command(name='lookup', help='Looks up the definition of a term in the glossary.')
    async def lookup(self, ctx, term: str):
        """Looks up the definition of a term in the glossary."""
        term = term.lower()
        if term in self.glossary:
            await ctx.send(f'Definition of `{term}`: {self.glossary[term]}')
        else:
            await ctx.send(f'Term `{term}` not found in the glossary.')

async def setup(bot):
    await bot.add_cog(Glossary(bot))