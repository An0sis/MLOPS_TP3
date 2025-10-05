import joblib

def sigmoid():
    code = (
    'float exp_approx(float x, int n_term){\n'
    '    float res = 0;\n'
    '    float power = 1;\n'
    '    float fact = 1;\n'
    '    for (int i = 0; i <= n_term; i++){\n'
    '        res += power / fact;\n'
    '        power *= x;\n'
    '        fact *= i+1;\n'
    '    }\n'
    '    return res;\n'
    '}\n'
    '\n'
    'float sigmoid(float x){\n'
    '    return 1 / (1 + exp_approx(-x,10));\n'
    '}\n'
    '\n'
    )
    return code
    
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
    # Properly flatten the intercept and coefficients
    thetas = [float(model.intercept_[0])] + model.coef_[0].tolist()
    code = (
    'int main(int argc, char *argv[]) {\n'
    '    float features[argc - 1];\n'
    '    for (int i = 0; i < argc - 1; i++) {\n'
    '        features[i] = atof(argv[i+1]);\n'
    '    }\n'
    '    float thetas[] = {' + ', '.join(map(str, thetas)) + '};\n'
    '    float result = sigmoid(prediction(thetas, features, argc - 1));\n'
    '    printf("%f\\n", result);\n'
    '    return 0;\n'
    '}\n')
    return code

def create_file(file_name: str, model):
    with open(file_name, 'w') as f:
        f.write('#include <stdio.h>\n#include <stdlib.h>\n\n')
        f.write(sigmoid())
        f.write(prediction())
        f.write('\n')
        f.write(create_main(model))
        
def compile_file(file_name: str):
    import os
    os.system(f'gcc -o model_sigmoid {file_name}')
    
def transpile_logistic_regression(model_path: str):
    model = joblib.load(model_path) 
    create_file('model_logistic.c', model)
    compile_file('model_logistic.c')