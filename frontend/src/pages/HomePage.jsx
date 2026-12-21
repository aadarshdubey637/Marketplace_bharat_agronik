import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { ArrowRight, Leaf, Shield, TrendingUp, Users, ChevronRight } from 'lucide-react';
import { productService } from '../services/productService';
import ProductCard from '../components/ProductCard';
import { useLanguage } from '../context/LanguageContext';

const HomePage = () => {
  const { t, language } = useLanguage();
  const [categories, setCategories] = useState([]);
  const [featuredProducts, setFeaturedProducts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [categoriesData, productsData] = await Promise.all([
        productService.getCategories(),
        productService.getProducts(),
      ]);

      setCategories(categoriesData.categories || []);
      setFeaturedProducts(productsData.slice(0, 6));
    } catch (error) {
      console.error('Error loading data:', error);
    } finally {
      setLoading(false);
    }
  };

  const features = [
    {
      icon: Leaf,
      title: t('qualityProducts'),
      description: t('qualityDesc'),
    },
    {
      icon: Shield,
      title: language === 'en' ? 'Trusted Sellers' : 'विश्वसनीय विक्रेता',
      description: language === 'en' ? 'Verified sellers with quality assurance' : 'गुणवत्ता आश्वासन के साथ सत्यापित विक्रेता',
    },
    {
      icon: TrendingUp,
      title: language === 'en' ? 'Transparent Pricing' : 'पारदर्शी मूल्य निर्धारण',
      description: language === 'en' ? 'Fair and competitive pricing for all products' : 'सभी उत्पादों के लिए निष्पक्ष और प्रतिस्पर्धी मूल्य',
    },
    {
      icon: Users,
      title: language === 'en' ? 'Simple Experience' : 'सरल अनुभव',
      description: language === 'en' ? 'Easy browsing, ordering, and checkout process' : 'आसान ब्राउज़िंग, ऑर्डरिंग और चेकआउट प्रक्रिया',
    },
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative pt-32 pb-20 overflow-hidden">
        {/* Background Decorations */}
        <div className="absolute inset-0 -z-10">
          <div className="absolute top-0 left-0 w-96 h-96 bg-primary/5 rounded-full blur-3xl" />
          <div className="absolute bottom-0 right-0 w-96 h-96 bg-accent/20 rounded-full blur-3xl" />
        </div>

        <div className="container mx-auto px-4 max-w-7xl">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            {/* Text Content */}
            <motion.div
              initial={{ opacity: 0, x: -50 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.8 }}
            >
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.2 }}
                className="inline-block glass-dark px-4 py-2 rounded-full mb-6"
              >
                <span className="text-primary font-semibold text-sm">
                  🌱 {t('welcomeTitle')}
                </span>
              </motion.div>

              <h1 className="text-4xl md:text-5xl lg:text-6xl font-display font-bold text-dark leading-tight mb-6">
                {language === 'en' ? (
                  <>Everything Your Farm Needs,{' '}<span className="text-primary">All in One Place</span></>
                ) : (
                  <>आपके खेत की हर ज़रूरत,{' '}<span className="text-primary">एक ही जगह</span></>
                )}
              </h1>

              <p className="text-base md:text-lg text-secondary mb-8 leading-relaxed">
                {t('welcomeSubtitle')}
              </p>

              <div className="flex flex-wrap gap-3 md:gap-4">
                <Link
                  to="/marketplace"
                  className="group bg-primary text-white px-6 md:px-8 py-3 md:py-4 rounded-xl font-semibold hover:bg-primary/90 transition-all hover:scale-105 flex items-center space-x-2 text-sm md:text-base"
                >
                  <span>{language === 'en' ? 'Explore Marketplace' : 'बाज़ार देखें'}</span>
                  <ArrowRight className="w-4 h-4 md:w-5 md:h-5 group-hover:translate-x-1 transition-transform" />
                </Link>

                <Link
                  to="/marketplace"
                  className="bg-white text-primary px-6 md:px-8 py-3 md:py-4 rounded-xl font-semibold border-2 border-primary hover:bg-primary hover:text-white transition-all text-sm md:text-base"
                >
                  {language === 'en' ? 'Browse Categories' : 'श्रेणियाँ देखें'}
                </Link>
              </div>
            </motion.div>

            {/* Hero Image */}
            <motion.div
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.8, delay: 0.3 }}
              className="relative"
            >
              <div className="glass rounded-3xl p-4 shadow-2xl">
                <img
                  src="https://images.unsplash.com/photo-1625246333195-78d9c38ad449?w=800"
                  alt="Agricultural Products"
                  className="rounded-2xl w-full h-[300px] md:h-[350px] lg:h-[400px] object-cover"
                />
              </div>

              {/* Floating Stats */}
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.8 }}
                className="absolute -bottom-4 -left-4 md:-bottom-6 md:-left-6 glass rounded-2xl p-3 md:p-4 shadow-xl"
              >
                <div className="flex items-center space-x-2 md:space-x-3">
                  <div className="bg-primary/10 rounded-xl p-2 md:p-3">
                    <Leaf className="w-5 h-5 md:w-6 md:h-6 text-primary" />
                  </div>
                  <div>
                    <p className="font-display font-bold text-xl md:text-2xl text-dark">100+</p>
                    <p className="text-xs md:text-sm text-secondary">Products</p>
                  </div>
                </div>
              </motion.div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* Categories Section */}
      {!loading && categories.length > 0 && (
        <section className="py-16">
          <div className="container mx-auto px-4 max-w-7xl">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              className="text-center mb-12"
            >
              <h2 className="text-4xl font-display font-bold text-dark mb-4">
                Shop by Category
              </h2>
              <p className="text-secondary text-lg max-w-2xl mx-auto">
                Find exactly what you need for your farm
              </p>
            </motion.div>

            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              {categories.map((category, index) => (
                <motion.div
                  key={category}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: index * 0.1 }}
                >
                  <Link
                    to={`/marketplace?category=${category}`}
                    className="group glass rounded-2xl p-6 text-center hover:shadow-xl transition-all hover:scale-105"
                  >
                    <div className="bg-primary/10 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-4 group-hover:bg-primary group-hover:scale-110 transition-all">
                      <Leaf className="w-8 h-8 text-primary group-hover:text-white transition-colors" />
                    </div>
                    <h3 className="font-display font-bold text-dark group-hover:text-primary transition-colors">
                      {category}
                    </h3>
                  </Link>
                </motion.div>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* Featured Products */}
      {!loading && featuredProducts.length > 0 && (
        <section className="py-16 bg-gradient-to-b from-transparent to-primary/5">
          <div className="container mx-auto px-4 max-w-7xl">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              className="flex justify-between items-center mb-12"
            >
              <div>
                <h2 className="text-4xl font-display font-bold text-dark mb-2">
                  Featured Products
                </h2>
                <p className="text-secondary">Popular items from our marketplace</p>
              </div>

              <Link
                to="/marketplace"
                className="hidden md:flex items-center space-x-2 text-primary font-semibold hover:gap-3 transition-all"
              >
                <span>View All</span>
                <ChevronRight className="w-5 h-5" />
              </Link>
            </motion.div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {featuredProducts.map((product, index) => (
                <ProductCard key={product.id} product={product} index={index} />
              ))}
            </div>

            <div className="text-center mt-8 md:hidden">
              <Link
                to="/marketplace"
                className="inline-flex items-center space-x-2 text-primary font-semibold hover:gap-3 transition-all"
              >
                <span>View All Products</span>
                <ChevronRight className="w-5 h-5" />
              </Link>
            </div>
          </div>
        </section>
      )}

      {/* Features Section */}
      <section className="py-20">
        <div className="container mx-auto px-4 max-w-7xl">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-center mb-12"
          >
            <h2 className="text-4xl font-display font-bold text-dark mb-4">
              {t('whyChoose')}
            </h2>
            <p className="text-secondary text-lg max-w-2xl mx-auto">
              {language === 'en' ? "We're committed to making agricultural shopping simple and reliable" : 'हम कृषि खरीदारी को सरल और विश्वसनीय बनाने के लिए प्रतिबद्ध हैं'}
            </p>
          </motion.div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {features.map((feature, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: index * 0.1 }}
                className="glass rounded-2xl p-6 text-center hover:shadow-xl transition-all group"
              >
                <div className="bg-primary/10 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-4 group-hover:bg-primary group-hover:scale-110 transition-all">
                  <feature.icon className="w-8 h-8 text-primary group-hover:text-white transition-colors" />
                </div>
                <h3 className="font-display font-bold text-lg text-dark mb-2">
                  {feature.title}
                </h3>
                <p className="text-secondary text-sm">{feature.description}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
};

export default HomePage;
