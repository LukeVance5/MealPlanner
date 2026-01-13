from fastmcp import FastMCP
from sqlmodel import Session, select
from models import Recipe, DietaryTag, RecipeDietaryLink
from backend.app.database import engine

# Initialize the MCP Server
mcp = FastMCP("MealPlanner")

@mcp.tool()
def search_recipes(dietary_restriction: str = None, max_calories: int = 2000):
    """
    Search the database for recipes that match a specific diet and calorie goal.
    Args:
        dietary_restriction: The name of the diet (e.g., 'Vegan', 'Keto').
        max_calories: The upper limit for calories per serving.
    """
    with Session(engine) as session:
        # Start the query
        statement = select(Recipe)
        
        # If the AI provides a restriction, filter the join table
        if dietary_restriction:
            statement = (
                statement.join(RecipeDietaryLink)
                .join(DietaryTag)
                .where(DietaryTag.name == dietary_restriction)
            )
        
        # Filter by calories
        statement = statement.where(Recipe.calories <= max_calories)
        
        results = session.exec(statement).all()
        return results

@mcp.tool()
def get_recipe_details(recipe_id: int):
    """Fetch full instructions and ingredients for a specific recipe ID."""
    with Session(engine) as session:
        recipe = session.get(Recipe, recipe_id)
        return recipe