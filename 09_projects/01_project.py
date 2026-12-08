
def list_all_videos(videos):
    pass

def add_video(videos):
    pass

videos = []


while true:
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
        