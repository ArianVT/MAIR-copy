"""Within this document, functions pertaining the extraction or retrieval
of data are stored.
"""

import pandas as pd

def retrieve_sentences(file_path: str) -> pd.DataFrame:
    """This function returns the dialog acts and their corresponding sentences
    from a file and puts these into a pandas dataframe.

    Parameters
    ----------
    file_path: str
        The path of the file which contents you wish to retrieve.

    Returns
    -------
    pd.DataFrame
        A table with the dialog act seperated from the actual sentence by columns.
    """
    return pd.read_table(file_path, header=None, names=['raw_sentences'])\
            .raw_sentences.str.split(n=1, expand=True)\
            .rename(columns={0:'dialog_act', 1:'sentence'})