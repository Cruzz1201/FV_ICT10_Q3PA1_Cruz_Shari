# practical actiivity 1 (conditional statements)
from pyscript import display, document

def compute (e):

    document.getElementById('result').innerHTML = " " #clears the previous result

    try : 
        # gets the value of the price and quantity
        cost = float(document.getElementById('num1').value)

        amount = int(document.getElementById('num2').value)

        if amount <= 0:
            display("The quantity must be 1 or more.", target="result")

        else:
            total = cost * amount

        #calcultae the applied discounts possible

        if total >= 200:
            discount = total * 0.10

        elif total >= 100:
            discount = total * 0.05

        else:
            discount = 0


        # to calculate the overall amount
        final_total = total - discount


        #to display the final receipt
        display(f'Initital Total = PHP {total:.2f}', target= 'result')
        display(f'Discount = PHP {discount:.2f}', target= 'result')
        display(f'Final Total = PHP {final_total:.2f}', target= 'result')

    

    except ValueError:
        # Handles incorrect values 
        document.getElementById("result").innerText = "Please enter numbers only."

  
