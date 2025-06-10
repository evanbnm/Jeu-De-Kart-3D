#version 330 core

// Variable de sortie (sera utilisé comme couleur)
out vec4 color;

in vec3 coordonnee_3d;

//Un Fragment Shader minimaliste
uniform vec4 rgb;

void main (void)
{
  color = vec4(coordonnee_3d, 1);
}