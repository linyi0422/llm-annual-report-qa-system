import os


def _with_sep(path):
    return os.path.abspath(path) + os.sep


PDF_TEXT_DIR = 'pdf_docs'
ERROR_PDF_DIR = 'error_pdfs'
CLASSIFY_PTUNING_PRE_SEQ_LEN = 512
KEYWORDS_PTUNING_PRE_SEQ_LEN = 256
NL2SQL_PTUNING_PRE_SEQ_LEN = 128
NL2SQL_PTUNING_MAX_LENGTH = 2200

_DEFAULT_BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
BASE_DIR = _with_sep(os.environ.get('LEGAL_QA_BASE_DIR', _DEFAULT_BASE_DIR))
DATA_PATH = _with_sep(os.path.join(BASE_DIR, 'data'))
NUM_PROCESSES = int(os.environ.get('LEGAL_QA_NUM_PROCESSES', '64'))

CLASSIFY_CHECKPOINT_PATH = os.environ.get(
    'LEGAL_QA_CLASSIFY_CKPT',
    os.path.join(
        BASE_DIR,
        'ptuning',
        'CLASSIFY_PTUNING',
        'output',
        'Fin-Train-chatglm2-6b-pt-512-2e-2',
        'checkpoint-400',
    ),
)

NL2SQL_CHECKPOINT_PATH = os.environ.get(
    'LEGAL_QA_NL2SQL_CKPT',
    os.path.join(
        BASE_DIR,
        'ptuning',
        'NL2SQL_PTUNING',
        'output',
        'Fin-Train-chatglm2-6b-pt-128-2e-2',
        'checkpoint-600',
    ),
)

KEYWORDS_CHECKPOINT_PATH = os.environ.get(
    'LEGAL_QA_KEYWORDS_CKPT',
    os.path.join(
        BASE_DIR,
        'ptuning',
        'KEYWORDS_PTUNING',
        'output',
        'Fin-Train-chatglm2-6b-pt-256-2e-2',
        'checkpoint-250',
    ),
)

XPDF_PATH = os.path.join(BASE_DIR, 'xpdf', 'bin64')
LLM_MODEL_DIR = os.environ.get(
    'LEGAL_QA_LLM_MODEL_DIR',
    os.path.join(DATA_PATH, 'pretrained_models', 'chatglm2-6b'),
)
