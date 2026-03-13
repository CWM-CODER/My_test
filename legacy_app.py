# legacy_app.py - Python 2 Code

def calculate_total(prices):
    """A mathematical function (High Complexity - Algorithm LLM)"""
    total = 0
    # xrange is Python 2 specific. It should become 'range' in Python 3.
    for i in xrange(len(prices)): 
        total += prices[i]
    
    # print without parentheses is Python 2 specific
    print "The calculated total is: " + str(total) 
    return total

def get_user_sql(user_id):
    """A database function (Data Specialist LLM)"""
    # The parser will see 'SELECT' and route this to GPT-4o (or your chosen SQL model)
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    print "Executing: " + query
    return query