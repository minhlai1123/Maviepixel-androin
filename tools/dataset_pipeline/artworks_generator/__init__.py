"""
MAVIE Artworks Generator Package.
Exports generators for all 10 categories, producing 500 high-quality pixel art master artworks
(50 artworks per category, numbered 0001 through 0050).
"""

from .animals import ANIMALS_ARTWORKS
from .animals_b2 import ANIMALS_B2_ARTWORKS
from .nature import NATURE_ARTWORKS
from .nature_b2 import NATURE_B2_ARTWORKS
from .flowers import FLOWERS_ARTWORKS
from .flowers_b2 import FLOWERS_B2_ARTWORKS
from .vehicles import VEHICLES_ARTWORKS
from .vehicles_b2 import VEHICLES_B2_ARTWORKS
from .food import FOOD_ARTWORKS
from .food_b2 import FOOD_B2_ARTWORKS
from .buildings import BUILDINGS_ARTWORKS
from .buildings_b2 import BUILDINGS_B2_ARTWORKS
from .sports import SPORTS_ARTWORKS
from .sports_b2 import SPORTS_B2_ARTWORKS
from .fantasy import FANTASY_ARTWORKS
from .fantasy_b2 import FANTASY_B2_ARTWORKS
from .cute import CUTE_ARTWORKS
from .cute_b2 import CUTE_B2_ARTWORKS
from .objects import OBJECTS_ARTWORKS
from .objects_b2 import OBJECTS_B2_ARTWORKS

ALL_ARTWORKS = (
    ANIMALS_ARTWORKS + ANIMALS_B2_ARTWORKS
    + NATURE_ARTWORKS + NATURE_B2_ARTWORKS
    + FLOWERS_ARTWORKS + FLOWERS_B2_ARTWORKS
    + VEHICLES_ARTWORKS + VEHICLES_B2_ARTWORKS
    + FOOD_ARTWORKS + FOOD_B2_ARTWORKS
    + BUILDINGS_ARTWORKS + BUILDINGS_B2_ARTWORKS
    + SPORTS_ARTWORKS + SPORTS_B2_ARTWORKS
    + FANTASY_ARTWORKS + FANTASY_B2_ARTWORKS
    + CUTE_ARTWORKS + CUTE_B2_ARTWORKS
    + OBJECTS_ARTWORKS + OBJECTS_B2_ARTWORKS
)
