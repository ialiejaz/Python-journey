import time
import sqlite3


con = sqlite3.connect('yt_videos_manager.db')
cur = con.cursor()

cur.execute('''
    CREATE TABLE IF NOT EXISTS yt_manager(
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                TIME TEXT NOT NULL
    )
''')

def list_videos():
    print("\n")
    print("*" * 70)
    cur.execute("SELECT * FROM yt_manager")
    for row in cur.fetchall():
        print(row)
    print("\n")
    print("*" * 70)

def add_video(name,time):
    
    cur.execute("INSERT INTO yt_manager(name,time) VALUES (?,?)",(name,time))
    con.commit()

def update_video(video_id,new_name,new_time):
   
    cur.execute("UPDATE yt_manager set name = ? ,time = ? WHERE id = ?",(new_name,new_time,video_id))
    con.commit()

def delete_video(video_id):
    
    cur.execute("DELETE FROM yt_manager WHERE id = ?",(video_id,))
    con.commit()


def main():
    while True:
        print("\n")
        print("*" * 70)
        print("\n Videos Manager | Select an option")
        print("1. List all videos")
        print("2. Add video")
        print("3. Update video")
        print("4. Delete video")
        print("5. Exit manager")
        choice = input("Enter choice: ")

        if choice == '1':
            list_videos()

        elif choice == '2':
            video_name = input("Enter video name: ")
            video_time = input("Enter video duration: ")
            add_video(video_name,video_time)

        elif choice == '3':
            video_id = input("Enter video ID: ")
            video_name = input("Enter video name to update: ")
            video_time = input("Enter video duration: ")
            update_video(video_id,video_name,video_time)

        elif choice == '4':
            video_id = input("Enter video ID to delete: ")
            delete_video(video_id)

        elif choice == '5':
            print("Exiting manager...")
            time.sleep(1)
            print("Manager exit successfull")
            time.sleep(1)
            break
        else:
            print("Invalid input!")

    con.close()

if __name__ == '__main__':
    main()
