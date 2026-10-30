import os

# Supported resolutions
SUPPORTED_RESOLUTIONS = [32, 64, 128, 256]
DEFAULT_RESOLUTION = 64

# Color Quantization Limits
MIN_COLORS = 8
MAX_COLORS = 24
DEFAULT_COLORS = 16

# Standard Categories
CATEGORIES = [
    'animals',
    'nature',
    'flowers',
    'vehicles',
    'food',
    'buildings',
    'sports',
    'objects',
    'fantasy',
    'cute'
]

# Duplicate Detection Threshold (Hamming distance on 64-bit dHash)
DHASH_SIZE = 8
DUPLICATE_HAMMING_THRESHOLD = 4

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, '..', '..'))
DATASET_DIR = os.path.join(PROJECT_ROOT, 'assets', 'dataset')
ARTWORKS_DIR = os.path.join(DATASET_DIR, 'artworks')
LOGS_DIR = os.path.join(PROJECT_ROOT, 'logs')
CHECKPOINT_FILE = os.path.join(BASE_DIR, 'checkpoint.json')

# Log file paths
LOG_SUCCESS = os.path.join(LOGS_DIR, 'success.log')
LOG_ERROR = os.path.join(LOGS_DIR, 'error.log')
LOG_DUPLICATE = os.path.join(LOGS_DIR, 'duplicate.log')
LOG_REJECTED = os.path.join(LOGS_DIR, 'rejected.log')
