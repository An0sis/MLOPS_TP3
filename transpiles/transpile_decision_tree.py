def prediction():
    code = (f''
        'int simple_tree(float* features, int n_features) {\n'
        '    return (features[0] <= 0.0) & (features[1] <= 0.0);\n'
        '}\n'
    )
    return code

def create_main():
    code = (
    'int main(int argc, char *argv[]) {\n'
    '    float features[argc - 1];\n'
    '    for (int i = 0; i < argc - 1; i++) {\n'
    '        features[i] = atof(argv[i+1]);\n'
    '    }\n'
    '    float result = simple_tree(features, argc-1);\n'
    '    printf("%f\\n", result);\n'
    '    return 0;\n'
    '}\n')
    return code

def create_file(file_name: str):
    with open(file_name, 'w') as f:
        f.write('#include <stdio.h>\n#include <stdlib.h>\n\n')
        f.write(prediction())
        f.write('\n')
        f.write(create_main())
        
def compile_file(file_name: str):
    import os
    os.system(f'gcc -o model_tree {file_name}')
    
def transpile_logistic_regression():
    create_file('model_tree.c')
    compile_file('model_tree.c')