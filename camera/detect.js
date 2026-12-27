// Finds objects away from the page, so scrolling, buttons and the picture stay smooth while it works.
importScripts("https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@4.22.0/dist/tf.min.js", "https://cdn.jsdelivr.net/npm/@tensorflow-models/coco-ssd@2.2.3/dist/coco-ssd.min.js");
let model;
(async () => {
  try {
    model = await cocoSsd.load({ base: "lite_mobilenet_v2" });
    await model.detect(new ImageData(640, 480));   // the first run is slow while it sets up
    postMessage({ ready: true });
  } catch (e) { postMessage({ error: String(e) }); }
})();
onmessage = async ({ data }) => {
  const t = performance.now();
  try { postMessage({ id: data.id, found: await model.detect(data.image, 12, .2), ms: performance.now() - t }); }
  catch (e) { postMessage({ id: data.id, found: [], ms: 0 }); }
};
