<a href="https://www.sapiensinteticos.com/"><img src="assets/banner.png" alt="Sint.fyi: open models for Krea 2, MiniMax H3, Z-Image Turbo, MOSS Image, FLUX.3 Klein and MiniMax Music 3 by Sapiens Sintéticos" width="100%"></a>

# Sint.fyi models

Open models for Krea 2, MiniMax H3, Z-Image Turbo, MOSS Image, FLUX.3 Klein and MiniMax Music 3. Each one does one job, and every sample on its page carries the prompt that made it: paste it, then change the subject.

The files live on Hugging Face, Civitai and ModelScope. This repo is the map, and [`models.json`](models.json) is the same map for agents and scripts.

## Get one

```bash
git clone https://github.com/inhabitants/sint-models && cd sint-models
python get.py                                             # the list
python get.py big-cities --base krea --comfy ~/ComfyUI    # into the right folder, checksum verified
python get.py big-cities --prompts                        # the prompts behind the samples
```

Python 3.8 or newer, nothing to install. LoRAs, the checkpoint and the workflows each go where ComfyUI looks for them.

Or paste this to your agent:

> Use github.com/inhabitants/sint-models to put Big Cities in my ComfyUI.

## What is here

- [Game assets](#game-assets): `sint-pixel` `sint-isometric` `sint-albedo` `sint-poses`
- [Places](#places): `big-cities`
- [Video on MiniMax H3](#video-on-minimax-h3): `smart-glasses-pov` `friends-pov` `inbt` `sint-turntable` `batkin` `opsint`
- [Illustration and painting](#illustration-and-painting): `ad-infinitum` `golden-age-fairy-tale` `tinta-bestiary` `ad-infinitum-press` `stormkeep` `black-peacock` `ever-after-inc` `garden-bestiary`
- [Edit one image](#edit-one-image): `sint-angle`
- [Photo and film](#photo-and-film): `biofoto` `vogne`
- [Music](#music): `sint-cabaret` `sint-cabaret-workflow`

## Game assets

<table>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA"><img src="previews/Krea-2-Sint-Pixel-Sprites-LoRA.webp" width="400" alt="Krea 2 Sint Pixel: pixel art game sprites"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA">Krea 2 Sint Pixel</a></b><br>
pixel art game sprites<br>
<sub>Trigger <code>sintpixel</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3050706">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Sint-Pixel-Sprites-LoRA">ModelScope</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Isometric-LoRA"><img src="previews/Krea-2-Sint-Isometric-LoRA.webp" width="400" alt="Krea 2 Sint Isometric: 2:1 isometric game assets"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Isometric-LoRA">Krea 2 Sint Isometric</a></b><br>
2:1 isometric game assets<br>
<sub>Trigger <code>sintiso</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3054567">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Isometric-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Sint-Isometric-LoRA">ModelScope</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures"><img src="previews/Krea-2-Sint-Albedo-Tileable-Textures.webp" width="400" alt="Krea 2 Sint Albedo: tileable game textures"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures">Krea 2 Sint Albedo</a></b><br>
tileable game textures<br>
<sub>Trigger <code>sintalbedo</code> · Runs on Krea 2, Z-Image Turbo and MOSS Image</sub><br>
<sub><a href="https://civitai.com/models/3049124">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Sint-Albedo-Tileable-Textures">ModelScope</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Poses-LoRA"><img src="previews/Krea-2-Sint-Poses-LoRA.webp" width="400" alt="Krea 2 Sint Poses: hard poses, one trigger each"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Poses-LoRA">Krea 2 Sint Poses</a></b><br>
hard poses, one trigger each<br>
<sub>Triggers <code>sintpose_alongamento</code> <code>sintpose_pouso</code> <code>sintpose_debrucos</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3069226">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Poses-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Sint-Poses-LoRA">ModelScope</a></sub>
</td>
</tr>
</table>

## Places

<table>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Big-Cities-LoRA"><img src="previews/Krea-2-Big-Cities-LoRA.webp" width="400" alt="Krea 2 Big Cities: architecture the size of mountains"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Big-Cities-LoRA">Krea 2 Big Cities</a></b><br>
architecture the size of mountains<br>
<sub>Trigger <code>bgctysint</code> · Runs on Krea 2 and Z-Image Turbo</sub><br>
<sub><a href="https://civitai.com/models/3053843">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Big-Cities-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Big-Cities-LoRA">ModelScope</a></sub>
</td>
<td width="50%"></td>
</tr>
</table>

## Video on MiniMax H3

<table>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Smart-Glasses-POV-H3-LoRA"><img src="previews/Smart-Glasses-POV-H3-LoRA.webp" width="400" alt="Smart Glasses POV: first person through smart glasses"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Smart-Glasses-POV-H3-LoRA">Smart Glasses POV</a></b><br>
first person through smart glasses<br>
<sub>Trigger <code>povsint</code> · Runs on MiniMax H3</sub><br>
<sub><a href="https://civitai.com/models/3040975">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Smart-Glasses-POV-H3-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Smart-Glasses-POV-H3-LoRA">ModelScope</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Friends-POV-H3-LoRA"><img src="previews/Friends-POV-H3-LoRA.webp" width="400" alt="Friend's POV: the video your friend shot on their phone"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Friends-POV-H3-LoRA">Friend's POV</a></b><br>
the video your friend shot on their phone<br>
<sub>Trigger <code>celsint</code> · Runs on MiniMax H3</sub><br>
<sub><a href="https://civitai.com/models/3040960">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Friends-POV-H3-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Friends-POV-H3-LoRA">ModelScope</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/INBT-Anime-Cel-Style-H3-LoRA"><img src="previews/INBT-Anime-Cel-Style-H3-LoRA.webp" width="400" alt="INBT: 2D anime cel style, bold lineart and flat color"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/INBT-Anime-Cel-Style-H3-LoRA">INBT</a></b><br>
2D anime cel style, bold lineart and flat color<br>
<sub>Trigger <code>inbtsint</code> · Runs on MiniMax H3</sub><br>
<sub><a href="https://civitai.com/models/3038668">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/INBT-Anime-Cel-Style-H3-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/INBT-Anime-Cel-Style-H3-LoRA">ModelScope</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Sint-Turntable-H3-Workflow"><img src="previews/Sint-Turntable-H3-Workflow.webp" width="400" alt="Sint Turntable: a 360° turntable from one image (workflow)"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Sint-Turntable-H3-Workflow">Sint Turntable</a></b><br>
a 360° turntable from one image (workflow)<br>
<sub>Runs on MiniMax H3</sub><br>
<sub><a href="https://civitai.com/models/3050807">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Sint-Turntable-H3-Workflow">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Sint-Turntable-H3-Workflow">ModelScope</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Batkin-H3-LoRA"><img src="previews/Batkin-H3-LoRA.webp" width="400" alt="Batkin: a black kitten with bat wings"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Batkin-H3-LoRA">Batkin</a></b><br>
a black kitten with bat wings<br>
<sub>Trigger <code>b4tk1n</code> · Runs on MiniMax H3</sub><br>
<sub><a href="https://civitai.com/models/3040516">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Batkin-H3-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Batkin-H3-LoRA">ModelScope</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Opsint-Anime-Opening-H3-LoRA"><img src="previews/Opsint-Anime-Opening-H3-LoRA.webp" width="400" alt="Opsint: an anime opening, one world per shot and hard cuts between them"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Opsint-Anime-Opening-H3-LoRA">Opsint</a></b><br>
an anime opening, one world per shot and hard cuts between them<br>
<sub>Trigger <code>opsint</code> · Runs on MiniMax H3</sub><br>
<sub><a href="https://civitai.com/models/3076170">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Opsint-Anime-Opening-H3-LoRA">Hugging Face</a></sub>
</td>
</tr>
</table>

## Illustration and painting

<table>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Ad-Infinitum-LoRA"><img src="previews/Krea-2-Ad-Infinitum-LoRA.webp" width="400" alt="Krea 2 Ad Infinitum: vintage ad illustration, 1885 to 1948"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Ad-Infinitum-LoRA">Krea 2 Ad Infinitum</a></b><br>
vintage ad illustration, 1885 to 1948<br>
<sub>Triggers <code>adincsint</code> <code>adnclsk</code> · Runs on Krea 2 and MOSS Image</sub><br>
<sub><a href="https://civitai.com/models/3039759">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Ad-Infinitum-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Ad-Infinitum-LoRA">ModelScope</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA"><img src="previews/Krea-2-Golden-Age-Fairy-Tale-LoRA.webp" width="400" alt="Krea 2 Golden Age Fairy Tale: ink and watercolor storybook plates"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA">Krea 2 Golden Age Fairy Tale</a></b><br>
ink and watercolor storybook plates<br>
<sub>Trigger <code>dulacsint</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3061044">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Golden-Age-Fairy-Tale-LoRA">ModelScope</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA"><img src="previews/Krea-2-Tinta-Bestiary-LoRA.webp" width="400" alt="Krea 2 Tinta Bestiary: everyday objects that walk, in ink"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA">Krea 2 Tinta Bestiary</a></b><br>
everyday objects that walk, in ink<br>
<sub>Trigger <code>tintasint</code> · Runs on Krea 2 and MOSS Image</sub><br>
<sub><a href="https://civitai.com/models/3047205">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Tinta-Bestiary-LoRA">ModelScope</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Ad-Infinitum-Press-MOSS-Image"><img src="previews/Ad-Infinitum-Press-MOSS-Image.webp" width="400" alt="MOSS Ad Infinitum Press: the vintage ad page merged into MOSS Image, no LoRA to load (checkpoint)"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Ad-Infinitum-Press-MOSS-Image">MOSS Ad Infinitum Press</a></b><br>
the vintage ad page merged into MOSS Image, no LoRA to load (checkpoint)<br>
<sub>Runs on MOSS Image</sub><br>
<sub><a href="https://civitai.com/models/3046306">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Ad-Infinitum-Press-MOSS-Image">Hugging Face</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Stormkeep-LoRA"><img src="previews/Krea-2-Stormkeep-LoRA.webp" width="400" alt="Krea 2 Stormkeep: epic romantic oil painting"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Stormkeep-LoRA">Krea 2 Stormkeep</a></b><br>
epic romantic oil painting<br>
<sub>Trigger <code>epcoilsint</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3058766">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Stormkeep-LoRA">Hugging Face</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Black-Peacock-LoRA"><img src="previews/Krea-2-Black-Peacock-LoRA.webp" width="400" alt="Krea 2 Black Peacock: Art Nouveau pen and ink, after Beardsley"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Black-Peacock-LoRA">Krea 2 Black Peacock</a></b><br>
Art Nouveau pen and ink, after Beardsley<br>
<sub>Trigger <code>beardsleysint</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3062504">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Black-Peacock-LoRA">Hugging Face</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Ever-After-Inc-LoRA"><img src="previews/Krea-2-Ever-After-Inc-LoRA.webp" width="400" alt="Krea 2 Ever After Inc: fairy tale plates where the magic is tech"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Ever-After-Inc-LoRA">Krea 2 Ever After Inc</a></b><br>
fairy tale plates where the magic is tech<br>
<sub>Trigger <code>eaincsint</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3040114">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Ever-After-Inc-LoRA">Hugging Face</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Garden-Bestiary-LoRA"><img src="previews/Krea-2-Garden-Bestiary-LoRA.webp" width="400" alt="Krea 2 Garden Bestiary: creatures from Bosch's Garden of Earthly Delights"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Garden-Bestiary-LoRA">Krea 2 Garden Bestiary</a></b><br>
creatures from Bosch's Garden of Earthly Delights<br>
<sub>Trigger <code>jardimsint</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3070699">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Garden-Bestiary-LoRA">Hugging Face</a></sub>
</td>
</tr>
</table>

## Edit one image

<table>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA"><img src="previews/Sint-Angle-FLUX-3-Klein-LoRA.webp" width="400" alt="Sint Angle: move the camera in one image, on FLUX.3 Klein"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA">Sint Angle</a></b><br>
move the camera in one image, on FLUX.3 Klein<br>
<sub>Triggers <code>Orbit the camera 90 degrees to the right around the subject, so we now see the subject in profile, facing the left edge of the frame</code> <code>Orbit the camera 90 degrees to the left around the subject, so we now see the subject in profile, facing the right edge of the frame</code> <code>Orbit the camera 180 degrees around the subject, so we now see the subject from behind</code> <code>Raise the camera to a bird's-eye view looking straight down at the scene</code> · Runs on FLUX.3 Klein</sub><br>
<sub><a href="https://civitai.com/models/3055122">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Sint-Angle-FLUX-3-Klein-LoRA">ModelScope</a></sub>
</td>
<td width="50%"></td>
</tr>
</table>

## Photo and film

<table>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Krea-2-Biofoto-LoRA"><img src="previews/Krea-2-Biofoto-LoRA.webp" width="400" alt="Krea 2 Biofoto: field photography of wildlife that never existed"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Krea-2-Biofoto-LoRA">Krea 2 Biofoto</a></b><br>
field photography of wildlife that never existed<br>
<sub>Trigger <code>biofotosint</code> · Runs on Krea 2</sub><br>
<sub><a href="https://civitai.com/models/3052652">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Krea-2-Biofoto-LoRA">Hugging Face</a> · <a href="https://www.modelscope.ai/models/borderless/Krea-2-Biofoto-LoRA">ModelScope</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/VOGNE-Magazine-Covers-MOSS-LoRA"><img src="previews/VOGNE-Magazine-Covers-MOSS-LoRA.webp" width="400" alt="VOGNE: fashion magazine covers with real text, on MOSS Image"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/VOGNE-Magazine-Covers-MOSS-LoRA">VOGNE</a></b><br>
fashion magazine covers with real text, on MOSS Image<br>
<sub>Trigger <code>VOGNE</code> · Runs on MOSS Image</sub><br>
<sub><a href="https://civitai.com/models/3058883">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/VOGNE-Magazine-Covers-MOSS-LoRA">Hugging Face</a></sub>
</td>
</tr>
</table>

## Music

<table>
<tr>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Sint-Cabaret-Music-3-LoRA"><img src="previews/Sint-Cabaret-Music-3-LoRA.webp" width="400" alt="Sint Cabaret: satirical cabaret songs in any language, on MiniMax Music 3"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Sint-Cabaret-Music-3-LoRA">Sint Cabaret</a></b><br>
satirical cabaret songs in any language, on MiniMax Music 3<br>
<sub>Trigger <code>sintcabaret</code> · Runs on MiniMax Music 3</sub><br>
<sub><a href="https://civitai.com/models/3069916">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Sint-Cabaret-Music-3-LoRA">Hugging Face</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://huggingface.co/Sapiensinteticos/Sint-Cabaret-Music-3-Workflow"><img src="previews/Sint-Cabaret-Music-3-Workflow.webp" width="400" alt="Sint Cabaret workflow: a theme in, a song out"></a><br>
<b><a href="https://huggingface.co/Sapiensinteticos/Sint-Cabaret-Music-3-Workflow">Sint Cabaret workflow</a></b><br>
a theme in, a song out<br>
<sub>Runs on MiniMax Music 3</sub><br>
<sub><a href="https://civitai.com/models/3070032">Civitai</a> · <a href="https://huggingface.co/Sapiensinteticos/Sint-Cabaret-Music-3-Workflow">Hugging Face</a></sub>
</td>
</tr>
</table>

## Run them

- **ComfyUI:** `get.py` puts the file in place; each model page has the steps and the strength.
- **Prompts:** every sample on Hugging Face and Civitai keeps the prompt and seed that made it.
- **New models** open one at a time on Hugging Face, then land here.

## Where they live

- [Hugging Face](https://huggingface.co/Sapiensinteticos): one repo per model, with the weights
- [Civitai](https://civitai.com/user/AriaMaiven): the full catalog, including models not mirrored yet
- [ModelScope](https://www.modelscope.ai/profile/borderless): the same files on ModelScope

## License

Each model ships under the license linked on its own page, plus its base model's license. This catalog (README, `models.json` and previews) is [CC BY 4.0](LICENSE.md), and `get.py` is MIT. Every preview is AI-generated.

Published as is, with no support promised.

Made at [Sapiens Sintéticos](https://www.sapiensinteticos.com/).
