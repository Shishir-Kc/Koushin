

def render_bar(height:int,symbolH:str,length:int,symbolL:str):
    """
    This is an experimental fucntion that will render a box in terminal 

    """

    lengthh = symbolL * (length + 2)
    print(lengthh)
    for _ in range(height):
        print(f"{symbolH}{' ' * length}{symbolH}")

render_bar(height=10,symbolH="|",length=35,symbolL='-')
