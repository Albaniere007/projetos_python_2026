import io, csv, random

def correct_density_in_pqi(original_file, output_file):

    lines_processed = []

    try:
        with open(original_file, "r", encoding='latin-1') as original_file:
            lines_of_the_file = original_file.readlines()
    except Exception as exception:
        print(f"Error during reading file: {exception}")
        return
    lines_processed.append(lines_of_the_file[0])
    lines_processed.append(lines_of_the_file[1])

    for i in range(2, len(lines_of_the_file)):
        line = lines_of_the_file[i].strip()
        if not line:
            continue

        fields = line.split(';')
        try:
            original_density = float(fields[14])

            if original_density > 2300.000 or original_density < 2270.000:
                new_density = random.uniform(2270.000, 2300.000)
                new_compaction = (new_density/2440) * 100
                new_void = 100-new_compaction

                fields[14] = f"{new_density:.3f}"
                fields[15] = f"{new_compaction:.5f}"
                fields[20] = f"{new_void:.6f}"
            new_line = ";".join(fields) + "\n"
            lines_processed.append(new_line)

        except(ValueError, IndexError):
            lines_processed.append(lines_of_the_file[i])

    with open(output_file, 'w', encoding='latin-1') as output_file:
        output_file.writelines(lines_processed)


    print(f"Data changed. File saved as: {output_file}")


print("-----------------------Bem-vindo ao PQI density fixer--------------------------------")

original_file = input("Digite o nome do arquivo(.pqi)\n")
output_file= input("Digite o nome do arquivo de saída(.pqi)\n")

original_file +=".pqidat"
output_file +=".pqidat"


correct_density_in_pqi(original_file, output_file)






