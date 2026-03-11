from GIF import GIF


def main():
    
    GIF_creator = GIF("/home/ngalantino/Pictures/OneDrive Mar 11 2026/", 500, "/home/ngalantino/Pictures/OneDrive Mar 11 2026/test.gif")

    GIF_creator.save()


if __name__ == "__main__":
    
    main()