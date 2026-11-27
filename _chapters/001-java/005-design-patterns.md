---
title: design patterns
slug: design patterns
abstract: must know if you want to write flexible and compact code.
---

## Functional requirements (FR)

- Support the core operation of design patterns
- Expose a clean API for external integration
- Enable CRUD operations for the main entity
- Provide validation and graceful error handling for user input

## Non-functional requirements (NFR)

- Handle at least 10 000 concurrent users
- Provide sub‑second response latency for read operations
- Ensure data is encrypted at rest and in transit
- Achieve 99.9 % availability
- Be horizontally scalable
- Log all critical operations with auditable trails

## Singleton Pattern

The Singleton pattern ensures a class has only one instance and provides a global point of access to that instance. Here's a Mermaid script for a class diagram illustrating the Singleton pattern:

```mermaid!
%%{init: {'theme':'forest',"messageAlign": "center","flowchart": { 'useMaxWidth':false,
"htmlLabels": true
}}}%%
classDiagram
    class Singleton {
        static instance: Singleton
        Singleton()
        static getInstance(): Singleton
    }
```

In the class diagram:
The Singleton class has a private static variable instance of type Singleton, which is the single instance of the class.
The constructor Singleton() is private, preventing the direct creation of objects.
The method getInstance() is static and provides access to the single instance of the class.

## Factory Method Pattern

The Factory Method pattern defines an interface for creating an object, but leaves the choice of its type to the subclasses, creating a factory for creating objects. Here's the corresponding Mermaid script for the class diagram:

```mermaid!
%%{init: {'theme':'forest',"messageAlign": "center","flowchart": { 'useMaxWidth':false,
"htmlLabels": true
}}}%%
classDiagram
    class Creator {
        factoryMethod(): Product
    }
    class ConcreteCreator {
        factoryMethod(): Product
    }
    class Product
    class ConcreteProduct
```

In the class diagram:
The Creator class declares the factory method, which returns an object of type Product.
The ConcreteCreator class overrides the factory method to return an instance of ConcreteProduct.
Both Product and ConcreteProduct are the products created by the factory method.

## Abstract Factory Pattern

The Abstract Factory pattern provides an interface for creating families of related or dependent objects without specifying their concrete classes.

```mermaid!
%%{init: {'theme':'forest',"messageAlign": "center","flowchart": { 'useMaxWidth':false,
''
"htmlLabels": true
}}}%%
classDiagram
    class AbstractFactory {
        createProductA() AbstractFactoryA
        createProductB() AbstractFactoryB
    }
    ConcreteFactory1 <|-- AbstractFactory
    ConcreteFactory2 <|-- AbstractFactory
    class AbstractProductA
    ConcreteProductA1 <|-- AbstractProductA
    ConcreteProductA2 <|-- AbstractProductA
    class AbstractProductB
    ConcreteProductB1 <|-- AbstractProductB
    ConcreteProductB2 <|-- AbstractProductB

```

In the class diagram:
The AbstractFactory interface declares methods for creating products of different types.
ConcreteFactory1 and ConcreteFactory2 implement the AbstractFactory interface, providing different implementations for creating products.
AbstractProductA and AbstractProductB are the abstract product types, which are implemented by concrete products such as ConcreteProductA1, ConcreteProductB2, and so on.

## Builder Pattern

The Builder pattern separates the construction of a complex object from its representation, allowing the same construction process to create different representations. Here's the Mermaid script for the class diagram illustrating the Builder pattern:

```mermaid!
%%{init: {'theme':'forest',"messageAlign": "center","flowchart": { 'useMaxWidth':false,
"htmlLabels": true
}}}%%
classDiagram
    class Director {
        builder: Builder
        construct(): void
        setBuilder(builder: Builder): void
    }
    class Builder {
        buildPart1(): void
        buildPart2(): void
        getResult(): Product
    }
    class ConcreteBuilder
    class Product
```

In the class diagram:
The Director class is responsible for constructing the product using a Builder instance.
The Builder interface declares methods for building different parts of the product and obtaining the final product.
ConcreteBuilder implements the Builder interface, providing the specific implementation for building the product.
Product is the complex object being constructed.

## Prototype Pattern

The Prototype pattern creates new objects by copying an existing object, known as the prototype. Here's the Mermaid script for the class diagram illustrating the Prototype pattern:

```mermaid!
%%{init: {'theme':'forest',"messageAlign": "center","flowchart": { 'useMaxWidth':false,
"htmlLabels": true
}}}%%
classDiagram
    class Prototype {
        clone(): Prototype
    }
    class ConcretePrototype1
    class ConcretePrototype2
```

In the class diagram:
The Prototype interface declares a method for cloning the object.
ConcretePrototype1 and ConcretePrototype2 are concrete classes that implement the Prototype interface, providing their own cloning behavior.

These class diagrams visually represent the structure and relationships of each creational design pattern, providing a clear understanding of their implementations.
