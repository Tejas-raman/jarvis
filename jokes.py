import pyjokes 

def tell_joke():
    return pyjokes.get_joke(
        language="en",
        category="neutral"
    )
    