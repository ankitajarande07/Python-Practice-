class AnkitaException(Exception):
    def __init__(self,num):
        self.num=num
    def __str__(self):
        return(f'{self.num} is not eligible...')
object = AnkitaException(20)
        