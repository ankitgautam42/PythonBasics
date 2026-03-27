try:
    with open("C:/Users/ankit/Desktop/test1.txt", 'r') as reader:
        reader.read()

except Exception as e:
    print(e)

finally:
    print("Cleaning up resources")

"""        
except:
    print("Somehow i reached this except block because there is failure in try block")
    """