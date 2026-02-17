class DataLoader:
    """Handles loading and processing of data files."""

    @staticmethod
    def load_dictionary(filename: str) -> dict[str, dict[str, list[int]]]:
        """
        Loads the given file's contents as a dictionary and returns it.
        """
        word_data = {}

        with open(filename, 'r') as file:
            lines = file.readlines()

            for i in range(1, len(lines)):
                line = lines[i].strip()
                parts = line.split(',', 2)

                if len(parts) < 3:
                    continue

                rating = float(parts[0])
                gender = parts[1]
                comment = parts[2]

                if rating < 2.5:
                    bucket_index = 0
                elif rating <= 3.5:
                    bucket_index = 1
                else:
                    bucket_index = 2

                words = comment.lower().split()

                for word in words:
                    if word not in word_data:
                        word_data[word] = {'W': [0, 0, 0], 'M': [0, 0, 0]}

                    word_data[word][gender][bucket_index] += 1

        return word_data
