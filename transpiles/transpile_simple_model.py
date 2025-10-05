import joblib

def prediction():
    code =  ('float prediction(float *thetas, float *features, int n_feature) { \n'
            '    float res = thetas[0];\n'
            '    for (int i = 0; i < n_feature - 1; i++) {\n'
            '      res += thetas[i+1] * features[i];\n'
            '    }\n'
            '    return res;\n'
            '}\n')
    return code

def create_main(model):
    thetas = [model.intercept_] + model.coef_.tolist()
    code = (
    'int main(int argc, char *argv[]) {\n'
    '    float features[argc - 1];\n'
    '    for (int i = 0; i < argc - 1; i++) {\n'
    '        features[i] = atof(argv[i+1]);\n'
    '    }\n'
    '    float thetas[] = {' + ', '.join(map(str, thetas)) + '};\n'
    '    float result = prediction(thetas, features, argc - 1);\n'
    '    printf("%f\\n", result);\n'
    '    return 0;\n'
    '}\n')
    return code

def create_file(file_name: str, model):
    with open(file_name, 'w') as f:
        f.write('#include <stdio.h>\n#include <stdlib.h>\n\n')
        f.write(prediction())
        f.write('\n')
        f.write(create_main(model))
        
def compile_file(file_name: str):
    import os
    os.system(f'gcc -o model {file_name}')
    
def transpile_linear_regression(model_path: str):
    model = joblib.load(model_path) 
    create_file('model_linear.c', model)
    compile_file('model_linear.c')