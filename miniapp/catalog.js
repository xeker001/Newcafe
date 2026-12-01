/* AFIYA catalog — 120 demo products, ready for extracted local images. */
(() => {
  'use strict';

  const fallbackImage = '/assets/black-hijab-fashion.svg';
  const collections = [
    ['Classic Hijabs','classic-hijabs','Hijoblar','Modal',149000],
    ['Premium Hijabs','premium-hijabs','Hijoblar','Premium modal',219000],
    ['Chiffon Hijabs','chiffon-hijabs','Hijoblar','Chiffon',139000],
    ['Jersey Hijabs','jersey-hijabs','Hijoblar','Cotton jersey',159000],
    ['Cotton Hijabs','cotton-hijabs','Hijoblar','Cotton voile',129000],
    ['Satin Hijabs','satin-hijabs','Hijoblar','Satin',179000],
    ['Printed Hijabs','printed-hijabs','Hijoblar','Printed chiffon',189000],
    ['Turkish Style Hijabs','turkish-style-hijabs','Hijoblar','Turkish viscose',209000],
    ['Everyday Hijabs','everyday-hijabs','Hijoblar','Viscose blend',119000],
    ['Luxury Collections','luxury-collections','Hijoblar','Silk-touch modal',289000],
    ['New Arrivals','new-arrivals','Hijoblar','Seasonal blend',199000],
    ['Special Collections','special-collections','Hijoblar','Limited-run blend',259000]
  ];
  const colors = [
    ['Ivory','#eee8dc'],['Sand Beige','#d7c2a8'],['Dusty Rose','#c99591'],['Soft Mocha','#927763'],
    ['Olive Mist','#a5a58b'],['Midnight','#34343c'],['Cocoa','#694d40'],['Lavender Grey','#aaa0ae'],
    ['Warm Taupe','#b2a08c'],['Soft Black','#292725']
  ];
  const patterns = ['soft plain','fine rib','tonal weave','botanical print','micro floral','soft stripe','marbled motif','textured plain','heritage pattern','contrast edge'];
  const styles = ['Classic','Airy','Signature','Everyday','Atelier','Soft drape','Lightweight','Textured','Premium','Limited'];
  const names = ['Lina','Amira','Safiya','Noor','Yasmin','Ayla','Mariam','Zahra','Inaya','Hana','Samira','Amina','Leila','Nadia','Malika','Soraya','Farah','Dalia','Rania','Zoya'];
  const descriptions = [
    'Yumshoq tushimi va kundalik nafisligi bilan tanlangan.',
    'Yengil qatlamlari bosh kiyimga chiroyli shakl beradi.',
    'Nafas oluvchi teksturasi uzoq vaqt qulaylik yaratadi.',
    'Muloyim jilo va silliq chet ishlovi bilan ajralib turadi.',
    'Ranglarning sokin uyg‘unligi zamonaviy obrazni to‘ldiradi.',
    'Mayin to‘qimasi va chiroyli drapirovkasi bilan sevimli tanlov.',
    'Maxsus kolleksiya uchun puxta tanlangan mato va tus.',
    'Sodda silueti kundalik va bayramona uslubga mos tushadi.',
    'Nozik naqshi va yumshoq matosi bilan obrazga o‘ziga xoslik qo‘shadi.',
    'Yengil va oson o‘raladigan, qulay parvarishli model.'
  ];

  const products = collections.flatMap(([collectionName, slug, category, material, basePrice], collectionIndex) =>
    Array.from({length: 10}, (_, itemIndex) => {
      const [colorName, colorHex] = colors[(collectionIndex * 3 + itemIndex) % colors.length];
      const pattern = patterns[(collectionIndex + itemIndex * 2) % patterns.length];
      const style = styles[(collectionIndex * 2 + itemIndex) % styles.length];
      const id = collectionIndex * 10 + itemIndex + 1;
      const stock = (collectionIndex + itemIndex) % 17 === 0 ? 0 : 4 + ((collectionIndex * 5 + itemIndex * 3) % 26);
      const offer = (collectionIndex * 10 + itemIndex) % 11 === 0;
      return {
        id, sku: `AF-${String(id).padStart(4,'0')}`,
        name: `${names[(collectionIndex * 7 + itemIndex) % names.length]} ${style} ${colorName}`,
        category, collection: collectionName, slug,
        color: colorName, colorHex, material, pattern, style,
        price: basePrice + (itemIndex % 5) * 10000 + (collectionIndex % 3) * 5000,
        description: `${descriptions[(collectionIndex * 3 + itemIndex) % descriptions.length]} ${material} mato, ${pattern} tekstura.`,
        image: fallbackImage, photos: [fallbackImage],
        imageSource: 'Demo fallback until extracted archive images are available',
        originalImagePath: null,
        available: stock > 0, availability: stock > 0 ? 'Mavjud' : 'Tugagan', stock,
        label: offer ? 'Maxsus narx' : (itemIndex === 0 ? 'Yangi' : ((collectionIndex + itemIndex) % 4 === 0 ? 'Tanlangan' : '')),
        featured: itemIndex === 0 || (collectionIndex + itemIndex) % 7 === 0,
        isNew: itemIndex === 0 || collectionIndex === 10,
        bestSeller: (collectionIndex * 2 + itemIndex) % 5 === 0,
        offer
      };
    })
  );

  async function fetchManifest() {
    const paths = ['/assets/hijabs/manifest.json','/images/hijabs/manifest.json','/public/images/hijabs/manifest.json'];
    let lastError = null;
    for (const path of paths) {
      try {
        const response = await fetch(path, {cache: 'force-cache'});
        if (!response.ok) throw new Error(`${path} returned ${response.status}`);
        return await response.json();
      } catch (error) {
        lastError = error;
      }
    }
    throw lastError || new Error('Image manifest not found');
  }

  function applyExtractedImages(manifest) {
    if (!Array.isArray(manifest.images) || manifest.images.length === 0) return 0;
    const hijabs = products.filter(product => product.category === 'Hijoblar');
    manifest.images.forEach((image, index) => {
      if (hijabs[index]) {
        hijabs[index].image = image.publicPath || image.path;
        hijabs[index].photos = [hijabs[index].image];
        hijabs[index].imageSource = 'Original uploaded AFIYA image';
        hijabs[index].originalImagePath = image.name;
      }
    });
    hijabs.forEach((product, index) => {
      if (!product.originalImagePath) {
        const image = manifest.images[index % manifest.images.length];
        product.image = image.publicPath || image.path;
        product.photos = [product.image];
        product.imageSource = 'Uploaded AFIYA image reused for demo variation';
      }
    });
    return manifest.images.length;
  }

  window.AFIYA_LOAD_UPLOADED_HIJABS = async function () {
    try {
      const manifest = await fetchManifest();
      const count = applyExtractedImages(manifest);
      window.AFIYA_EXTRACTED_IMAGE_COUNT = count;
      window.dispatchEvent(new CustomEvent('afiya:uploaded-images-ready', {detail: {count, archive: manifest.archive, paths: manifest.images.map(image => image.publicPath || image.path)}}));
      window.dispatchEvent(new CustomEvent('afiya:catalog-images-ready'));
      return {count, archive: manifest.archive, invalid: manifest.invalid || []};
    } catch (error) {
      window.AFIYA_EXTRACTED_IMAGE_COUNT = 0;
      window.dispatchEvent(new CustomEvent('afiya:uploaded-images-error', {detail: {message: error.message}}));
      return {count: 0, error: error.message};
    }
  };

  window.AFIYA_VALIDATE_CATALOG = function () {
    const required = ['id','name','category','color','material','price','description','image','available','stock','featured','isNew','bestSeller','offer'];
    const ids = new Set();
    const problems = [];
    products.forEach((product, index) => {
      required.forEach(key => {
        if (product[key] === undefined || product[key] === null || product[key] === '') problems.push(`Row ${index + 1}: missing ${key}`);
      });
      if (ids.has(product.id)) problems.push(`Duplicate ID ${product.id}`);
      ids.add(product.id);
      if (!Number.isFinite(product.price) || product.price <= 0) problems.push(`Invalid price at ID ${product.id}`);
      if (!/^\/(?:assets|images)\//.test(product.image)) problems.push(`Invalid local image path at ID ${product.id}`);
    });
    return {count: products.length, uniqueIds: ids.size, problems};
  };

  window.AFIYA_DEMO_PRODUCTS = products;
  window.AFIYA_DEMO_PHOTOS = [fallbackImage];
  window.AFIYA_COLLECTIONS = collections.map(([name, slug]) => ({name, slug}));
})();
