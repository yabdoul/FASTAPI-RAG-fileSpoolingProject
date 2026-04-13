class invalidPathException(Exception): 
    def __init__(self , path : str ): 
        super().__init__(f" invalid path {path}")    