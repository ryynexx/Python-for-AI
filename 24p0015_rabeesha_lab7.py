temperature = ["25.3C", "error", " 30.5C", "N/A", "27.8C", "29C", " 31.1 C "]

data = list(map(lambda x: x.strip().strip("C").strip(), temperature))


digits = list(filter(lambda x: x.replace('.','',1).isdigit(), data))


valid = list(map(float,digits))


avg = sum(valid)/len(valid)

print("Average Temperature: ",avg)


def read_in_chunks(filename,chunk_size=3):
    file = open(filename,"r")
    chunk =[]
    for line in file:
        chunk.append(line.strip())
        if len(chunk) == chunk_size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk

def main():
    print("****** Welcome to the Cats Page! ******")
    print("Here's Why Cats Are the Best\n")

    reader = read_in_chunks("cat-obsession.txt")


    for chunk in reader:
        for line in chunk:
            print(line)
        user_input = input("\nPress Enter to load more (or type 'q' to stop): ")
        if user_input.lower() == 'q':
            print("\nYou stopped early. The cats will be disappointed!")
            return
    print("\nYou love cats so much that you've exhausted the content. Well done!")


if __name__ == "__main__":
    main()