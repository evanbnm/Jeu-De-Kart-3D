#version 330 core

out vec4 color;

in vec3 coordonnee_3d;
in vec3 coordonnee_3d_locale;
in vec3 vnormale;
in vec3 vColor;
in vec2 vUV;

uniform sampler2D tex; 
uniform vec4 u_color;

vec3 light = vec3(0.5, 30.0, 0.5); 

void main(void)
{
    vec3 n = normalize(vnormale);
    vec3 d = normalize(light - coordonnee_3d_locale);
    vec3 r = reflect(-d, n);
    vec3 o = normalize(-coordonnee_3d_locale);

    float diffuse  = 1.2 * clamp(dot(n, d), 0.0, 1.0);
    float specular = 1.2 * pow(clamp(dot(r, o), 0.0, 1.0), 128.0);
    float ambiant  = 1.2;

    vec4 texColor = texture(tex, vUV);
    vec4 baseColor = vec4(vColor, 1.0) * texColor * u_color;


    float lighting = ambiant + diffuse;


    vec3 rgb = baseColor.rgb * lighting + specular * vec3(1.0);
    float alpha = baseColor.a;  // préserve l'alpha combiné

    color = vec4(rgb, alpha);
}

