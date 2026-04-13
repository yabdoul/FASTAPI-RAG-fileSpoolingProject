class FileNotFoundException(Exception):  
    def __init__(self  , file_name :  str ):  
        super().__init__(f"{file_name} doesnt Exist")        
        