import sqlite3

db_path = 'loveWishListDB.db'

def get_user(telegramID):
    
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute('SELECT userID FROM Users WHERE userID = ?', (telegramID,))
    user = cursor.fetchall()
    
    connection.close()
    if(user): 
        return user
    else:
        add_user(telegramID)
        
def get_sub_user(telegramID):
    
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute('SELECT userSubscribeID FROM Users WHERE userID = ?', (telegramID,))
    user = cursor.fetchall()
    
    connection.close()
    return user
        
def add_user(telegramID):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute('INSERT INTO Users (userID, userSubscribeID) VALUES (?,?)', (telegramID,'null'))
    
    connection.commit()
    connection.close()
    
def subscribe_user(subscribeID, telegramID):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute('UPDATE Users SET userSubscribeID = ? WHERE userID = ?', (subscribeID,telegramID,))
    
    connection.commit()
    connection.close()
    
def create_wishlist_item(telegramID, nameItem):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute('INSERT INTO WishList (ItemName, UserID) VALUES (?,?)', (nameItem,telegramID,))
    
    connection.commit()
    connection.close()
    
def add_wishlist_item_url(telegramID, nameItem, url):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute('UPDATE WishList SET ItemURL = ? WHERE UserID = ? AND ItemName = ?', ( url,telegramID,nameItem,))
    
    connection.commit()
    connection.close()
    
def get_wish_list(telegramID):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute('SELECT ItemName, ItemURL FROM WishList WHERE UserID = ?', (telegramID,))
    list = cursor.fetchall()
    
    connection.close()
    
    return list