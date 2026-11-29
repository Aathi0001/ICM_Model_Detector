import mysql.connector
from mysql.connector import Error

# Establish a connection to your MySQL database
try:
    connection = mysql.connector.connect(
        host='Aathisivaganesh.mysql.pythonanywhere-services.com',
        database='Aathisivaganesh$file',
        user='Aathisivaganesh',
        password='Aathi@2003'
    )

    if connection.is_connected():
        cursor = connection.cursor()

        # Create the "Place" table if it doesn't exist
        create_table_query = '''CREATE TABLE IF NOT EXISTS Place (id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(255),image LONGBLOB,des TEXT);'''
        cursor.execute(create_table_query)

        img_paths = [
            "./img/1.jpg", "./img/2.jpg", "./img/3.jpg", "./img/4.jpg", "./img/5.jpg",
            "./img/6.jpg", "./img/7.jpg", "./img/8.jpg", "./img/9.jpg", "./img/10.jpg",
            "./img/11.jpg", "./img/12.jpg", "./img/13.jpg", "./img/14.jpg", "./img/15.jpg",
            "./img/16.jpg", "./img/17.jpg", "./img/18.jpg", "./img/19.jpg", "./img/20.jpg",
            "./img/21.jpg", "./img/22.jpg", "./img/23.jpg", "./img/24.jpg", "./img/25.jpg"
        ]

        file = [
            (1, "Septoria", "Septoria are ascomycete pycnidia-producing fungi that cause numerous leaf spot diseases on field crops, forages and many vegetables including tomatoes which are known to contract Septoria musiva from nearby cottonwood trees, and is responsible for yield losses."),
            (2, "Early Blight", "Early blight can infect the fruit through the calyx or stem attachment in the immature green or red stage and can produce distinct target-like lesions "),
            (3, "Anthracnose", "Anthracnose is a disease infecting mostly fruits caused by Colletotrichum coccodes, a fungus that favors warm temperatures and wet conditions"),
            (4, "Tomato pith necrosis", "Tomato Pith Necrosis is caused by Pseudomonas corrugata and other soil-borne species of Pseudomonas."),
            (5, "Bacterial Speck", "Bacterial speck infects tomato plants with Pseudomonas syringae during persistent cool, wet weather. Yellow tissue surrounds small."),
            (6, "Fusarium", "Fusarium is a large fungal genus that is widely distributed in the environment, mostly known for its plant pathogenicity. Rarely, it is involved in human pathology, where the type of infection caused is highly dependent upon the portal of entry and the immune status of the host."),
            (7, "Powdery Mildew", "Powdery mildew fungi, including the one that is a pathogen on tomato, are exceptions and prefer dry conditions. "),
            (8, "Calcium deficiency", "Calcium deficiency is a plant disorder that can be caused by insufficient level of biologically available calcium in the growing medium, but is more frequently a product of low transpiration of the whole plant or more commonly the affected tissue."),
            (9, "canker", "Bacterial canker is easily spread in wet weather, and gardening in damp conditions can spread the infection throughout the garden."),
            (10, "Damping Off", "A frustrating fungal tomato plant disease, damping off causes sudden collapse of seedlings or failure to germinate."),
            (11, "Buckeye rot", "Buckeye rot is a disease of the fruit caused by the fungus Phytophthora nicotianae var. parasitica. "),
            (12, "Leaf spots", "Preventing leaf spot and fruit rot diseases · Look at lower leaves for leaf spots. · Remove infected leaves and rotten fruit from the garden."),
            (13, "Bacterial wilt", "Lower leaves may drop before wilting. Pathogen is mostly confined to vascular region; in advantage cases, it may invade the cortex and pith and cause yellow brown discolouration of tissues."),
            (14, "Leaf curl", "Leaf curl disease is characterized by severe stunting of the plants with downward rolling and crinkling of the leaves. The newly emerging leaves exhibit slight yellow coloration and later they also show curling symptoms."),
            (15, "Mosaic", "The disease is characterized by light and dark green mottling on the leaves often accompanied by wilting of young leaves in sunny days when plants first become infected."),
            (16, "Tomato spotted wilt disease", "Affected plants may have a one sided growth habit or may be entirely stunted and have drooping leaves, suggesting a wilt"),
            (17, "Fusarium wilt", "In young plants, symptom consists of clearing of veinlet and dropping of petioles. In field, yellowing of the lower leaves first and affected leaflets wilt and die."),
            (18, "Cucumber Mosaic Virus", "Virus-infected plants are stunted, often with poorly expanded leaves. Plants are bushy in appearance. Leaves may be mottled, and often have a “shoestring” appearance. Fruit are small and misshaped."),
            (19, "Spotted Wilt", "Fruit are malformed, with raised yellow, red, and green mottled bull’s eye rings. Plants from which fruit are harvested are stunted, with older leaves turning yellow. Leaves show yellow speckling, with dark streaks along the petiole. Growing tips of the leaves may die. The virus is carried by flower and onion thrips that have carried the virus from infected weeds and ornamentals."),
            (20, "Salt Damage", "Excess salt accumulates in the tomato plant in the older leaves. Leaves turn yellow, and will eventually fall off. The plant is stunted and not vigorous, but other symptoms may be lacking. Tomatoes are relatively salt tolerant."),
            (21, "Phosphorus Deficiency", "Phosphorus deficiency is most often manifested as purpling of the leaves, particularly the leaf veins. In severe cases the whole plant may take on a purple hue. Tomato roots growing in cold soil, either in the greenhouse or the field, take up phosphorus poorly. Deficient plants lose vigor and yield poorly."),
            (22, "Tomato yellow leaf curl", "Tomato yellow leaf curl virus (TYLCV) is not seed-borne but is transmitted by whiteflies."),
            (23, "Gray leaf spot", "Preventing leaf spot and fruit rot diseases · Plant tomatoes where no tomatoes, potatoes, peppers or eggplants have been for the past 3-4 years."),
            (24, "Calcium deficiency", "Calcium deficiency is a plant disorder that can be caused by insufficient level of biologically available calcium in the growing medium, but is more frequently a product of low transpiration of the whole plant or more commonly the affected tissue."),
            (25, "Verticillium", "Verticillium is a genus of fungi in the division Ascomycota, and are an anamorphic form of the family Plectosphaerellaceae.")
        ]

        for i, (id, name, description) in enumerate(file):
            img_data = open(img_paths[i], "rb").read()
            insert_query = '''INSERT INTO Place (name, image, des) VALUES (%s, %s, %s)'''
            record_data = (name, img_data, description)
            cursor.execute(insert_query, record_data)
            connection.commit()

except Error as e:
    print(f"Error: {e}")
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
