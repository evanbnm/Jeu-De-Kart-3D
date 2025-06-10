#version 330 core

// Variable d'entrée, ici la position
layout (location = 0) in vec3 position;

//Un Vertex Shader minimaliste

out vec3 coordonnee_3d;
uniform vec4 translation;
uniform mat4 rotation;
uniform mat4 projection;
void main (void)
{
  //Coordonnees du sommet
  coordonnee_3d = position;
  gl_Position = projection * (rotation * vec4(position,1.0) + translation);
}

