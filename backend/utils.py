# Crop price mapping (₹)
crop_price = {
    "rice": 2200,
    "wheat": 2100,
    "maize": 1800,
    "cotton": 6000,
    "sugarcane": 3000,
    "banana": 4000,
    "mango": 8000
}


def predict_crop(model, input_array):
    prediction = model.predict(input_array)
    return prediction[0]


def recommend_crop(model, input_array):
    probs = model.predict_proba(input_array)[0]
    crops = model.classes_

    crop_profit = []

    for i in range(len(crops)):
        crop = crops[i]
        probability = probs[i]
        price = crop_price.get(crop, 2000)

        score = probability * price
        crop_profit.append((crop, round(score, 2)))

    crop_profit.sort(key=lambda x: x[1], reverse=True)

    return crop_profit[:3]