import json
import time

file_name = 'yt.txt'

def load_data():
    try:
        with open(file_name,'r') as file:
            return json.load(file)
        
    except FileNotFoundError:
        return []

def save_data(videos):
    with open(file_name,'w') as file:
        return json.dump(videos,file)
    print("\n")
    print("*" * 70)

def list_all_videos(videos):
    print("\n")
    print("*" * 70)
    for index,video in enumerate(videos,start=1):
        print(f"{index}. {video['name']} Duration: {video['time']}")
    print("\n")
    print("*" * 70)

def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video duration: ")
    videos.append({'name': name, 'time': time})
    save_data(videos)

def update_video(videos):
    list_all_videos(videos)
    index = int(input("Enter file no. to update: "))
    if 1 <= index <= len(videos):
        name = input("Enter new name: ")
        time = input("Enter new duration: ")
        videos[index - 1] = {'name':name, 'time':time}
        save_data(videos)
    else:
        print("Invalid input!")

def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter video no. to delete: "))
    if 1 <= index <= len(videos):
        del videos[index - 1]
        save_data(videos)
    else:
        print("Invalid input!")


def exit(videos):
    pass

def main():
    videos = load_data()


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
        

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                time.sleep(1)
                print("Exiting program....")
                time.sleep(1)
                print("Program ended!")
                break
            case _:
                print("Invalid choice!")

if __name__ == "__main__":
    main()        