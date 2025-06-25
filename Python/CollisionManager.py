class CollisionManager:
    def __init__(self):
        pass


    def apply_collision(self, obj1, obj2, axe=None):
        """Applique la détection de collision entre deux objets"""
        if axe is None:
            axe = self.detect_collision_and_axe(obj1, obj2)
            self.handle_collision(obj1, obj2, axe)
        else:
            if self.detect_collision(obj1, obj2):
                self.handle_collision(obj1, obj2, axe)

                
    def detect_collision(self, obj1, obj2):
        """Détecte une collision entre deux objets 3D en utilisant AABB"""
         # Calcul des coins min/max à partir du centre
        min1 = [obj1.position[i] - obj1.size[i] / 2 for i in range(3)]
        max1 = [obj1.position[i] + obj1.size[i] / 2 for i in range(3)]
        min2 = [obj2.position[i] - obj2.size[i] / 2 for i in range(3)]
        max2 = [obj2.position[i] + obj2.size[i] / 2 for i in range(3)]

        # Détection de collision AABB
        return (min1[0] < max2[0] and max1[0] > min2[0] and
                min1[1] < max2[1] and max1[1] > min2[1] and
                min1[2] < max2[2] and max1[2] > min2[2])
    

    def handle_collision(self, obj1, obj2, axe):
        """Gère la collision entre deux objets en fonction de l'axe de collision"""
        if axe == 'x':
            obj1.velocity[0] = 0
            if obj1.position[0] < obj2.position[0]:
                obj1.position[0] = obj2.position[0] - (obj2.size[0] + obj1.size[0]) / 2
            else:
                obj1.position[0] = obj2.position[0] + (obj2.size[0] + obj1.size[0]) / 2

        elif axe == 'y':
            obj1.velocity[1] = 0
            if obj1.position[1] < obj2.position[1]:
                obj1.position[1] = obj2.position[1] - (obj2.size[1] + obj1.size[1]) / 2
            else:
                obj1.position[1] = obj2.position[1] + (obj2.size[1] + obj1.size[1]) / 2

        elif axe == 'z':
            obj1.velocity[2] = 0
            if obj1.position[2] < obj2.position[2]:
                obj1.position[2] = obj2.position[2] - (obj2.size[2] + obj1.size[2]) / 2
            else:
                obj1.position[2] = obj2.position[2] + (obj2.size[2] + obj1.size[2]) / 2


    def detect_axe_collision(self, obj1, obj2):
        """Détecte l'axe de collision entre deux objets"""
        # Calcul des overlaps sur chaque axe
        overlaps = []
        for i in range(3):
            min1 = obj1.position[i] - obj1.size[i] / 2
            max1 = obj1.position[i] + obj1.size[i] / 2
            min2 = obj2.position[i] - obj2.size[i] / 2
            max2 = obj2.position[i] + obj2.size[i] / 2
            overlap = min(max1, max2) - max(min1, min2)
            overlaps.append(overlap)
        min_overlap = min(overlaps)
        axe_index = overlaps.index(min_overlap)
        axe = ['x', 'y', 'z'][axe_index]
        return axe
    

    def detect_collision_and_axe(self, obj1, obj2):
        """Détecte une collision et l'axe de collision entre deux objets"""
        if self.detect_collision(obj1, obj2):
            axe = self.detect_axe_collision(obj1, obj2)
            return axe
        
        
    